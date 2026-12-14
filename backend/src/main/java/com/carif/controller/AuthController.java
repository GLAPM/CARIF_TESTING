package com.carif.controller;

import com.carif.entity.RoleEntity;
import com.carif.entity.UserEntity;
import com.carif.repository.RoleRepository;
import com.carif.repository.UserRepository;
import com.carif.security.HmacTokenService;
import com.carif.service.EmailOtpService;
import com.carif.service.LoginAttemptService;
import com.carif.service.SocTelemetryService;
import com.carif.service.TokenRevocationService;
import com.carif.util.PhoneUtils;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.core.ParameterizedTypeReference;
import org.springframework.http.HttpMethod;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.http.client.SimpleClientHttpRequestFactory;
import org.springframework.security.core.Authentication;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.client.RestClientException;
import org.springframework.web.client.RestTemplate;

import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.time.LocalDateTime;
import java.util.LinkedHashMap;
import java.util.Map;

@RestController
@RequestMapping("/api/auth")
public class AuthController {

    private static final String GOOGLE_CLIENT_ID =
            "759764568177-o1viicfkcfmjup70b3lgoc77qe7fmijm.apps.googleusercontent.com";

    private final UserRepository userRepo;
    private final RoleRepository roleRepo;
    private final PasswordEncoder passwordEncoder;
    private final HmacTokenService tokenService;
    private final SocTelemetryService socService;
    private final EmailOtpService emailOtpService;
    private final LoginAttemptService loginAttemptService;
    private final TokenRevocationService revocationService;
    private final int maxFailedLogins;

    public AuthController(UserRepository userRepo,
                          RoleRepository roleRepo,
                          PasswordEncoder passwordEncoder,
                          HmacTokenService tokenService,
                          SocTelemetryService socService,
                          EmailOtpService emailOtpService,
                          LoginAttemptService loginAttemptService,
                          TokenRevocationService revocationService,
                          @Value("${carif.soc.max-failed-logins:5}") int maxFailedLogins) {
        this.userRepo = userRepo;
        this.roleRepo = roleRepo;
        this.passwordEncoder = passwordEncoder;
        this.tokenService = tokenService;
        this.socService = socService;
        this.emailOtpService = emailOtpService;
        this.loginAttemptService = loginAttemptService;
        this.revocationService = revocationService;
        this.maxFailedLogins = maxFailedLogins;
    }

    @PostMapping("/login")
    public ResponseEntity<?> login(@RequestBody Map<String, String> req, HttpServletRequest request) {
        String email = req.getOrDefault("email", "").trim().toLowerCase();
        String password = req.getOrDefault("password", "");
        String ip = socService.extractClientIp(request);
        String ua = request.getHeader("User-Agent");
        SocTelemetryService.AttackDetection attack = socService.detectAuthAttack(email, password);

        UserEntity user = userRepo.findByEmailIgnoreCase(email).orElse(null);
        if (user == null) {
            if (attack != null) {
                Map<String, Object> attackMeta = new LinkedHashMap<>();
                attackMeta.put("reason", "INJECTION_PAYLOAD_BLOCKED");
                attackMeta.put("attackVector", attack.eventType());
                attackMeta.put("signature", attack.signature());
                attackMeta.put("emailInputLength", email.length());
                attackMeta.put("email", SocTelemetryService.truncate(email, 150));
                attackMeta.put("passwordContainsPayload", socService.detectAuthAttack(null, password) != null);
                socService.logEvent(null, email, attack.eventType(), attack.mitreTechnique(),
                        attack.threatScore(), attack.severity(), "DETECTED",
                        ip, null, null, "/api/auth/login", ua, attackMeta,
                        "Phát hiện tấn công " + attack.eventType() + " (MITRE " + attack.mitreTechnique()
                                + ") tại form đăng nhập; PreparedStatement/BCrypt đã vô hiệu hóa payload.");
            } else {
                socService.logEvent(null, email, "BRUTE_FORCE", "T1110.001", 55, "MEDIUM", "DETECTED",
                        ip, null, null, "/api/auth/login", ua,
                        Map.of("reason", "ACCOUNT_NOT_FOUND", "email", SocTelemetryService.truncate(email, 150)),
                        "Thử đăng nhập với tài khoản không tồn tại.");
            }
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body(Map.of(
                    "error", "INVALID_CREDENTIALS",
                    "message", "Email hoặc mật khẩu không chính xác."
            ));
        }

        if (user.isLocked()) {
            return ResponseEntity.status(HttpStatus.LOCKED).body(Map.of(
                    "error", "ACCOUNT_LOCKED",
                    "locked", true,
                    "message", "Tài khoản đã bị khóa tự động bởi Trung tâm Giám sát SOC."
            ));
        }

        if (!passwordEncoder.matches(password, user.getPasswordHash())) {
            // Tăng bộ đếm lỗi nguyên tử (PESSIMISTIC_WRITE row lock) tránh race condition khi bắn nhiều request song song
            LoginAttemptService.FailedLoginOutcome outcome = loginAttemptService.recordFailedAttempt(email, maxFailedLogins);
            if (!outcome.userExists()) {
                return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body(Map.of(
                        "error", "INVALID_CREDENTIALS",
                        "message", "Email hoặc mật khẩu không chính xác."
                ));
            }
            if (outcome.alreadyLocked()) {
                return ResponseEntity.status(HttpStatus.LOCKED).body(Map.of(
                        "error", "ACCOUNT_LOCKED",
                        "locked", true,
                        "message", "Tài khoản đã bị khóa tự động bởi Trung tâm Giám sát SOC."
                ));
            }

            UserEntity updatedUser = outcome.user();
            int nextAttempts = outcome.nextAttempts();
            boolean autoLocked = outcome.autoLockedNow();

            String eventType = attack != null
                    ? attack.eventType()
                    : (autoLocked ? "ACCOUNT_LOCKED" : "BRUTE_FORCE");
            String mitre = attack != null ? attack.mitreTechnique() : "T1110.001";
            int score = attack != null
                    ? (autoLocked ? 95 : Math.max(90, attack.threatScore()))
                    : (autoLocked ? 92 : Math.min(80, 35 + nextAttempts * 10));
            String severity = attack != null
                    ? "CRITICAL"
                    : (autoLocked ? "CRITICAL" : (nextAttempts >= 3 ? "HIGH" : "MEDIUM"));
            String note = attack != null
                    ? ("Phát hiện " + attack.eventType() + " (MITRE " + mitre + ") nhắm vào tài khoản tồn tại ("
                    + nextAttempts + "/" + maxFailedLogins + (autoLocked ? " -> Tự động khóa tài khoản)." : ")."))
                    : (autoLocked
                    ? "Vượt quá " + maxFailedLogins + " lần nhập sai liên tiếp -> Tự động khóa tài khoản."
                    : "Đăng nhập sai mật khẩu (" + nextAttempts + "/" + maxFailedLogins + ").");

            Map<String, Object> failMeta = new LinkedHashMap<>();
            failMeta.put("attempts", nextAttempts);
            failMeta.put("maxAllowed", maxFailedLogins);
            failMeta.put("autoLocked", autoLocked);
            if (attack != null) {
                failMeta.put("attackVector", attack.eventType());
                failMeta.put("signature", attack.signature());
                failMeta.put("passwordContainsPayload", true);
            }

            socService.logEvent(
                    updatedUser.getId(),
                    updatedUser.getEmail(),
                    eventType,
                    mitre,
                    score,
                    severity,
                    autoLocked ? "CONTAINED" : "DETECTED",
                    ip,
                    null,
                    null,
                    "/api/auth/login",
                    ua,
                    failMeta,
                    note
            );

            if (autoLocked) {
                revocationService.revokeAllForUser(updatedUser.getId());
                socService.autoBlacklistIp(ip, "Brute-Force vượt " + maxFailedLogins + " lần trên " + updatedUser.getEmail(),
                        "SOC Auto-Ban: T1110.001", 92, null);
            }

            return ResponseEntity.status(autoLocked ? HttpStatus.LOCKED : HttpStatus.UNAUTHORIZED).body(Map.of(
                    "error", autoLocked ? "ACCOUNT_LOCKED" : "INVALID_CREDENTIALS",
                    "locked", autoLocked,
                    "failedAttempts", nextAttempts,
                    "maxAllowed", maxFailedLogins,
                    "message", autoLocked
                            ? "Tài khoản đã bị KHÓA TỰ ĐỘNG sau " + maxFailedLogins + " lần sai!"
                            : "Sai mật khẩu (" + nextAttempts + "/" + maxFailedLogins + ")."
            ));
        }

        user = loginAttemptService.recordLoginSuccess(user.getId(), ip);
        if (user.isLocked()) {
            return ResponseEntity.status(HttpStatus.LOCKED).body(Map.of(
                    "error", "ACCOUNT_LOCKED",
                    "locked", true,
                    "message", "Tài khoản đã bị khóa tự động bởi Trung tâm Giám sát SOC."
            ));
        }

        String roleCode = user.getRole().getCode();
        socService.logEvent(user.getId(), user.getEmail(), "AUTH_SUCCESS", "T1078.003", 5, "INFO", "RESOLVED",
                ip, null, null, "/api/auth/login", ua,
                Map.of("role", roleCode, "authType", "PASSWORD_BCRYPT"),
                "Đăng nhập thành công.");

        return ResponseEntity.ok(buildAuthSuccessResponse(user));
    }

    @PostMapping("/google")
    public ResponseEntity<?> googleLogin(@RequestBody(required = false) Map<String, String> req,
                                         HttpServletRequest request) {
        String idToken = req != null ? req.getOrDefault("idToken", "").trim() : "";
        if (idToken.isBlank()) {
            return ResponseEntity.badRequest().body(Map.of(
                    "error", "MISSING_ID_TOKEN",
                    "message", "Thiếu idToken xác thực từ Google Identity Services."
            ));
        }

        String ip = socService.extractClientIp(request);
        String ua = request.getHeader("User-Agent");

        Map<String, Object> tokenInfo;
        try {
            SimpleClientHttpRequestFactory factory = new SimpleClientHttpRequestFactory();
            factory.setConnectTimeout(5000);
            factory.setReadTimeout(5000);
            RestTemplate restTemplate = new RestTemplate(factory);

            String verifyUrl = "https://oauth2.googleapis.com/tokeninfo?id_token="
                    + URLEncoder.encode(idToken, StandardCharsets.UTF_8);
            ResponseEntity<Map<String, Object>> googleResp = restTemplate.exchange(
                    verifyUrl,
                    HttpMethod.GET,
                    null,
                    new ParameterizedTypeReference<>() {}
            );
            tokenInfo = googleResp.getBody();
        } catch (RestClientException ex) {
            socService.logEvent(null, "google-oauth-unknown", "AUTH_FAILED", "T1078.004", 45, "MEDIUM", "DETECTED",
                    ip, null, null, "/api/auth/google", ua,
                    Map.of("authType", "GOOGLE_OAUTH2", "reason", "GOOGLE_TOKENINFO_REJECTED"),
                    "Xác thực Google id_token thất bại hoặc token đã hết hạn.");
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body(Map.of(
                    "error", "INVALID_GOOGLE_TOKEN",
                    "message", "Google ID Token không hợp lệ hoặc đã hết hạn."
            ));
        }

        String aud = tokenInfo != null && tokenInfo.get("aud") != null
                ? String.valueOf(tokenInfo.get("aud")).trim()
                : "";
        if (!aud.isBlank() && !GOOGLE_CLIENT_ID.equals(aud)) {
            socService.logEvent(null, "google-oauth-aud-mismatch", "AUTH_FAILED", "T1078.004", 65, "HIGH", "DETECTED",
                    ip, null, null, "/api/auth/google", ua,
                    Map.of("authType", "GOOGLE_OAUTH2", "reason", "AUD_MISMATCH", "aud", aud),
                    "Google ID Token không khớp Google Client ID của CAR:IF.");
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body(Map.of(
                    "error", "INVALID_GOOGLE_CLIENT",
                    "message", "Google ID Token không thuộc ứng dụng CAR:IF."
            ));
        }

        if (tokenInfo != null && "false".equalsIgnoreCase(String.valueOf(tokenInfo.get("email_verified")))) {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body(Map.of(
                    "error", "EMAIL_NOT_VERIFIED",
                    "message", "Email Google chưa được xác minh."
            ));
        }

        String email = tokenInfo != null && tokenInfo.get("email") != null
                ? String.valueOf(tokenInfo.get("email")).trim().toLowerCase()
                : "";
        if (email.isBlank()) {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body(Map.of(
                    "error", "INVALID_GOOGLE_TOKEN",
                    "message", "Không thể trích xuất email hợp lệ từ tài khoản Google."
            ));
        }

        String googleName = tokenInfo.get("name") != null
                ? String.valueOf(tokenInfo.get("name")).trim()
                : "";
        if (googleName.isBlank()) {
            googleName = email.contains("@") ? email.substring(0, email.indexOf('@')) : email;
        }

        UserEntity user = userRepo.findByEmailIgnoreCase(email).orElse(null);
        boolean isNewUser = (user == null);

        if (isNewUser) {
            RoleEntity customerRole = roleRepo.findByCode("CUSTOMER")
                    .or(() -> roleRepo.findById(1L))
                    .orElseThrow(() -> new IllegalStateException("Role CUSTOMER not seeded"));

            UserEntity newUser = new UserEntity();
            newUser.setRole(customerRole);
            newUser.setFullName(googleName);
            newUser.setEmail(email);
            newUser.setPhone(null);
            newUser.setPasswordHash("GOOGLE_OAUTH2");
            newUser.setTier("Standard Member");
            newUser.setActive(true);
            newUser.setLocked(false);
            newUser.setFailedLoginAttempts(0);
            newUser.setLastLoginAt(LocalDateTime.now());
            newUser.setLastLoginIp(ip);
            user = userRepo.save(newUser);
        } else {
            if (user.isLocked()) {
                return ResponseEntity.status(HttpStatus.LOCKED).body(Map.of(
                        "error", "ACCOUNT_LOCKED",
                        "locked", true,
                        "message", "Tài khoản đã bị khóa tự động bởi Trung tâm Giám sát SOC."
                ));
            }
            user.setFailedLoginAttempts(0);
            user.setLastLoginAt(LocalDateTime.now());
            user.setLastLoginIp(ip);
            userRepo.save(user);
        }

        String roleCode = user.getRole().getCode();
        socService.logEvent(
                user.getId(),
                user.getEmail(),
                isNewUser ? "GOOGLE_OAUTH_REGISTER" : "AUTH_SUCCESS",
                "T1078.004",
                5,
                "INFO",
                "RESOLVED",
                ip,
                null,
                null,
                "/api/auth/google",
                ua,
                Map.of("role", roleCode, "authType", "GOOGLE_OAUTH2", "newUser", isNewUser),
                isNewUser
                        ? "Tự động đăng ký tài khoản CUSTOMER và đăng nhập qua Google OAuth."
                        : "Đăng nhập thành công qua Google OAuth."
        );

        return ResponseEntity.ok(buildAuthSuccessResponse(user));
    }

    private Map<String, Object> buildAuthSuccessResponse(UserEntity user) {
        String roleCode = user.getRole().getCode();
        String token = tokenService.issueToken(
                user.getId(),
                user.getEmail(),
                roleCode,
                user.getFullName(),
                user.getPasswordHash()
        );

        Map<String, Object> userDto = new LinkedHashMap<>();
        userDto.put("id", user.getId());
        userDto.put("fullName", user.getFullName());
        userDto.put("email", user.getEmail());
        userDto.put("phone", user.getPhone());
        userDto.put("role", roleCode);
        userDto.put("tier", user.getTier());

        return Map.of(
                "token", token,
                "user", userDto
        );
    }

    @PostMapping("/send-email-otp")
    public ResponseEntity<?> sendEmailOtp(@RequestBody(required = false) Map<String, String> req,
                                          HttpServletRequest request) {
        String email = req != null ? emailOtpService.normalizeEmail(req.get("email")) : "";
        String purpose = req != null ? req.getOrDefault("purpose", "REGISTER").trim().toUpperCase() : "REGISTER";

        try {
            emailOtpService.validateEmailFormat(email);
        } catch (IllegalArgumentException ex) {
            SocTelemetryService.AttackDetection attack = socService.detectAuthAttack(email, null);
            if (attack != null) {
                socService.logEvent(null, email, attack.eventType(), attack.mitreTechnique(),
                        attack.threatScore(), attack.severity(), "DETECTED",
                        socService.extractClientIp(request), null, null, "/api/auth/send-email-otp",
                        request.getHeader("User-Agent"),
                        Map.of("attackVector", attack.eventType(), "signature", attack.signature(), "purpose", purpose),
                        "Phát hiện payload " + attack.eventType() + " (MITRE " + attack.mitreTechnique() + ") tại endpoint OTP.");
            }
            return ResponseEntity.badRequest().body(Map.of("message", ex.getMessage()));
        }

        if ("REGISTER".equals(purpose) && userRepo.existsByEmailIgnoreCase(email)) {
            return ResponseEntity.status(HttpStatus.CONFLICT).body(Map.of(
                    "message", "Email đã tồn tại trong hệ thống CAR:IF. Vui lòng đăng nhập."
            ));
        }
        if ("RESET_PASSWORD".equals(purpose) && !userRepo.existsByEmailIgnoreCase(email)) {
            return ResponseEntity.status(HttpStatus.NOT_FOUND).body(Map.of(
                    "message", "Không tìm thấy tài khoản nào đăng ký với email này."
            ));
        }

        try {
            emailOtpService.sendOtp(email, purpose);
            socService.logEvent(null, email, "EMAIL_OTP_SENT", "T1078", 5, "INFO", "RESOLVED",
                    socService.extractClientIp(request), null, null, "/api/auth/send-email-otp",
                    request.getHeader("User-Agent"), Map.of("purpose", purpose),
                    "Đã gửi mã OTP 6 chữ số qua Gmail SMTP.");
            return ResponseEntity.ok(Map.of(
                    "sent", true,
                    "email", email,
                    "expiresInSeconds", 180,
                    "resendCooldownSeconds", 60,
                    "message", "Mã OTP 6 chữ số đã được gửi tới " + email + " (hiệu lực 3 phút)."
            ));
        } catch (IllegalStateException ex) {
            return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(Map.of("message", ex.getMessage()));
        }
    }

    @PostMapping("/verify-email-otp")
    public ResponseEntity<?> verifyEmailOtp(@RequestBody(required = false) Map<String, String> req) {
        String email = req != null ? emailOtpService.normalizeEmail(req.get("email")) : "";
        String otp = req != null ? req.getOrDefault("otp", "") : "";
        try {
            emailOtpService.verifyOtp(email, otp);
            return ResponseEntity.ok(Map.of(
                    "verified", true,
                    "email", email,
                    "message", "Xác thực mã OTP Gmail thành công!"
            ));
        } catch (IllegalArgumentException ex) {
            return ResponseEntity.badRequest().body(Map.of(
                    "verified", false,
                    "message", ex.getMessage()
            ));
        }
    }

    @PostMapping("/reset-password")
    public ResponseEntity<?> resetPasswordWithOtp(@RequestBody(required = false) Map<String, String> req,
                                                  HttpServletRequest request) {
        String email = req != null ? emailOtpService.normalizeEmail(req.get("email")) : "";
        String otp = req != null ? req.getOrDefault("otp", "").trim() : "";
        String newPassword = req != null ? req.getOrDefault("newPassword", "") : "";

        if (newPassword.length() < 6) {
            return ResponseEntity.badRequest().body(Map.of("message", "Mật khẩu mới phải có tối thiểu 6 ký tự."));
        }
        UserEntity user = userRepo.findByEmailIgnoreCase(email).orElse(null);
        if (user == null) {
            return ResponseEntity.status(HttpStatus.NOT_FOUND).body(Map.of("message", "Không tìm thấy tài khoản với email này."));
        }

        try {
            emailOtpService.verifyAndConsumeOtp(email, otp);
        } catch (IllegalArgumentException ex) {
            return ResponseEntity.badRequest().body(Map.of("message", ex.getMessage()));
        }

        user.setPasswordHash(passwordEncoder.encode(newPassword));
        user.setFailedLoginAttempts(0);
        user.setLocked(false);
        user.setLockedUntil(null);
        userRepo.save(user);
        revocationService.revokeAllForUser(user.getId());

        socService.logEvent(user.getId(), user.getEmail(), "PASSWORD_RESET_OTP", "T1078", 15, "INFO", "RESOLVED",
                socService.extractClientIp(request), null, null, "/api/auth/reset-password",
                request.getHeader("User-Agent"), Map.of("method", "GMAIL_OTP"),
                "Đặt lại mật khẩu qua Gmail OTP thành công.");

        return ResponseEntity.ok(Map.of(
                "reset", true,
                "email", user.getEmail(),
                "message", "Đặt lại mật khẩu mới thành công! Vui lòng đăng nhập lại."
        ));
    }

    @PostMapping("/register")
    public ResponseEntity<?> register(@RequestBody Map<String, String> req, HttpServletRequest request) {
        String fullName = req.getOrDefault("fullName", "").trim();
        String email = req.getOrDefault("email", "").trim().toLowerCase();
        String phone = req.getOrDefault("phone", "").trim();
        String password = req.getOrDefault("password", "");
        String otp = req.getOrDefault("otp", "").trim();
        String ip = socService.extractClientIp(request);
        String ua = request.getHeader("User-Agent");

        if (fullName.isBlank() || email.isBlank() || phone.isBlank() || password.length() < 6) {
            return ResponseEntity.badRequest().body(Map.of("message", "Vui lòng điền đầy đủ thông tin (mật khẩu tối thiểu 6 ký tự)."));
        }
        String normalizedPhone;
        try {
            normalizedPhone = PhoneUtils.normalizeVietnamPhone(phone);
        } catch (IllegalArgumentException ex) {
            return ResponseEntity.badRequest().body(Map.of("message", ex.getMessage()));
        }
        if (userRepo.existsByEmailIgnoreCase(email)) {
            return ResponseEntity.status(HttpStatus.CONFLICT).body(Map.of("message", "Email đã tồn tại trong hệ thống."));
        }

        boolean otpValid;
        if (!otp.isBlank()) {
            try {
                emailOtpService.verifyAndConsumeOtp(email, otp);
                otpValid = true;
            } catch (IllegalArgumentException ex) {
                return ResponseEntity.badRequest().body(Map.of("message", ex.getMessage()));
            }
        } else {
            otpValid = emailOtpService.consumeVerifiedEmail(email);
        }
        if (!otpValid) {
            return ResponseEntity.badRequest().body(Map.of("message", "Vui lòng xác thực mã OTP gửi về Gmail trước khi hoàn tất đăng ký."));
        }

        RoleEntity customerRole = roleRepo.findByCode("CUSTOMER")
                .or(() -> roleRepo.findById(1L))
                .orElseThrow(() -> new IllegalStateException("Role CUSTOMER not seeded"));

        UserEntity u = new UserEntity();
        u.setRole(customerRole);
        u.setFullName(fullName);
        u.setEmail(email);
        u.setPhone(normalizedPhone);
        u.setPasswordHash(passwordEncoder.encode(password));
        u.setTier("Standard Member");
        u.setActive(true);
        u.setLocked(false);
        u.setFailedLoginAttempts(0);
        u.setLastLoginAt(LocalDateTime.now());
        u.setLastLoginIp(ip);
        UserEntity saved = userRepo.save(u);

        socService.logEvent(
                saved.getId(),
                saved.getEmail(),
                "AUTH_REGISTER",
                "T1078.003",
                5,
                "INFO",
                "RESOLVED",
                ip,
                null,
                null,
                "/api/auth/register",
                ua,
                Map.of("role", "CUSTOMER", "tier", "Standard Member"),
                "Đăng ký tài khoản CUSTOMER mới thành công."
        );

        Map<String, Object> body = new LinkedHashMap<>(buildAuthSuccessResponse(saved));
        body.put("id", saved.getId());
        body.put("email", saved.getEmail());
        body.put("role", saved.getRole().getCode());
        body.put("message", "Đăng ký tài khoản CUSTOMER thành công.");
        return ResponseEntity.status(HttpStatus.CREATED).body(body);
    }

    @PostMapping("/logout")
    public ResponseEntity<?> logout(HttpServletRequest request) {
        String header = request.getHeader("Authorization");
        String ip = socService.extractClientIp(request);
        String ua = request.getHeader("User-Agent");
        if (header != null && header.startsWith("Bearer ")) {
            String token = header.substring(7).trim();
            Map<String, Object> claims = tokenService.verifyAndDecode(token);
            if (claims != null) {
                String jti = claims.get("jti") != null ? String.valueOf(claims.get("jti")) : null;
                long exp = claims.get("exp") instanceof Number n ? n.longValue() : System.currentTimeMillis();
                Long uid = claims.get("uid") instanceof Number n ? n.longValue() : null;
                String email = claims.get("sub") != null ? String.valueOf(claims.get("sub")) : "anonymous";
                revocationService.revokeToken(jti, exp);
                socService.logEvent(uid, email, "AUTH_LOGOUT", "T1078", 5, "INFO", "RESOLVED",
                        ip, null, null, "/api/auth/logout", ua,
                        Map.of("revokedJti", jti != null ? jti : ""),
                        "Đăng xuất và thu hồi JWT trước hạn.");
            }
        }
        return ResponseEntity.ok(Map.of("loggedOut", true, "message", "Đã đăng xuất và thu hồi phiên đăng nhập."));
    }

    @GetMapping("/me")
    public ResponseEntity<?> me(Authentication auth) {
        if (auth == null || !(auth.getPrincipal() instanceof UserEntity user)) {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body(Map.of("authenticated", false));
        }
        Map<String, Object> profile = new LinkedHashMap<>();
        profile.put("authenticated", true);
        profile.put("id", user.getId());
        profile.put("fullName", user.getFullName());
        profile.put("email", user.getEmail());
        profile.put("phone", user.getPhone());
        profile.put("role", user.getRole().getCode());
        profile.put("tier", user.getTier());
        return ResponseEntity.ok(profile);
    }

    @RequestMapping(value = "/me/phone", method = {RequestMethod.PATCH, RequestMethod.POST})
    public ResponseEntity<?> updateMyPhone(@RequestBody Map<String, String> body, Authentication auth) {
        if (auth == null || !(auth.getPrincipal() instanceof UserEntity user)) {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body(Map.of("message", "Vui lòng đăng nhập để cập nhật số điện thoại."));
        }
        String normalizedPhone;
        try {
            normalizedPhone = PhoneUtils.normalizeVietnamPhone(body != null ? body.get("phone") : null);
        } catch (IllegalArgumentException ex) {
            return ResponseEntity.badRequest().body(Map.of("message", ex.getMessage()));
        }
        user.setPhone(normalizedPhone);
        UserEntity saved = userRepo.save(user);

        Map<String, Object> userDto = new LinkedHashMap<>();
        userDto.put("id", saved.getId());
        userDto.put("fullName", saved.getFullName());
        userDto.put("email", saved.getEmail());
        userDto.put("phone", saved.getPhone());
        userDto.put("role", saved.getRole().getCode());
        userDto.put("tier", saved.getTier());

        Map<String, Object> resp = new LinkedHashMap<>();
        resp.put("updated", true);
        resp.put("phone", saved.getPhone());
        resp.put("user", userDto);
        return ResponseEntity.ok(resp);
    }

    @PostMapping("/report-403")
    public ResponseEntity<?> report403(@RequestBody(required = false) Map<String, Object> body,
                                       Authentication auth,
                                       HttpServletRequest request) {
        String ip = socService.extractClientIp(request);
        Long uid = null;
        String email = body != null && body.get("email") != null ? String.valueOf(body.get("email")) : "anonymous";
        String role = body != null && body.get("role") != null ? String.valueOf(body.get("role")) : "CUSTOMER";

        if (auth != null && auth.getPrincipal() instanceof UserEntity user) {
            uid = user.getId();
            email = user.getEmail();
            role = user.getRole().getCode();
        }

        String endpoint = body != null && body.get("endpoint") != null ? String.valueOf(body.get("endpoint")) : "/frontend/admin.html";
        String requiredRole = body != null && body.get("requiredRole") != null ? String.valueOf(body.get("requiredRole")) : "STAFF_RBAC";
        socService.logEvent(
                uid,
                email,
                "FORBIDDEN_403",
                "T1078",
                78,
                "HIGH",
                "DETECTED",
                ip,
                null,
                null,
                endpoint,
                request.getHeader("User-Agent"),
                Map.of("role", role, "requiredRole", requiredRole, "httpStatus", 403, "clientGuard", true),
                "Tài khoản quyền " + role + " cố tình truy cập trái phép phân hệ yêu cầu quyền " + requiredRole + "."
        );

        return ResponseEntity.status(HttpStatus.FORBIDDEN).body(Map.of(
                "status", 403,
                "error", "FORBIDDEN",
                "redirectUrl", "403.html",
                "socLogged", true
        ));
    }
}
