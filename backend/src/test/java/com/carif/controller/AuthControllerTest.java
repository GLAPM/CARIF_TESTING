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
import jakarta.servlet.http.HttpServletRequest;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.http.HttpStatus;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;

import java.util.Map;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class AuthControllerTest {

    private static final String EMAIL = "test@carif.vn";

    @Mock UserRepository userRepo;
    @Mock RoleRepository roleRepo;
    @Mock HmacTokenService tokenService;
    @Mock SocTelemetryService socService;
    @Mock EmailOtpService emailOtpService;
    @Mock LoginAttemptService loginAttemptService;
    @Mock TokenRevocationService revocationService;
    @Mock HttpServletRequest request;

    private final PasswordEncoder encoder = new BCryptPasswordEncoder(4);
    private AuthController controller;

    @BeforeEach
    void setUp() {
        controller = new AuthController(userRepo, roleRepo, encoder, tokenService, socService,
                emailOtpService, loginAttemptService, revocationService, 5);
        lenient().when(socService.extractClientIp(request)).thenReturn("127.0.0.1");
    }

    private UserEntity existingUser() {
        RoleEntity role = new RoleEntity();
        role.setCode("CUSTOMER");
        UserEntity u = new UserEntity();
        u.setId(1L);
        u.setRole(role);
        u.setEmail(EMAIL);
        u.setFullName("Test User");
        u.setPasswordHash(encoder.encode("123456"));
        when(userRepo.findByEmailIgnoreCase(EMAIL)).thenReturn(Optional.of(u));
        return u;
    }

    private Map<String, String> credentials(String password) {
        return Map.of("email", EMAIL, "password", password);
    }

    @Test
    @DisplayName("JU-07: Đăng nhập đúng trả 200 và token")
    void loginSuccess() {
        UserEntity u = existingUser();
        when(loginAttemptService.recordLoginSuccess(1L, "127.0.0.1")).thenReturn(u);
        when(tokenService.issueToken(any(), anyString(), anyString(), anyString(), anyString()))
                .thenReturn("jwt-test");

        var response = controller.login(credentials("123456"), request);

        assertEquals(HttpStatus.OK, response.getStatusCode());
        assertEquals("jwt-test", ((Map<?, ?>) response.getBody()).get("token"));
    }

    @Test
    @DisplayName("JU-08: Email không tồn tại trả 401")
    void loginUnknownEmail() {
        when(userRepo.findByEmailIgnoreCase(EMAIL)).thenReturn(Optional.empty());

        var response = controller.login(credentials("123456"), request);

        assertEquals(HttpStatus.UNAUTHORIZED, response.getStatusCode());
    }

    @Test
    @DisplayName("JU-09: Sai mật khẩu trả 401 kèm số lần sai")
    void loginWrongPassword() {
        UserEntity u = existingUser();
        when(loginAttemptService.recordFailedAttempt(EMAIL, 5))
                .thenReturn(new LoginAttemptService.FailedLoginOutcome(u, true, false, 1, false));

        var response = controller.login(credentials("sai"), request);

        assertEquals(HttpStatus.UNAUTHORIZED, response.getStatusCode());
        assertEquals(1, ((Map<?, ?>) response.getBody()).get("failedAttempts"));
    }

    @Test
    @DisplayName("JU-10: Sai lần thứ 5 trả 423 và thu hồi phiên")
    void loginFifthWrongPassword() {
        UserEntity u = existingUser();
        when(loginAttemptService.recordFailedAttempt(EMAIL, 5))
                .thenReturn(new LoginAttemptService.FailedLoginOutcome(u, true, false, 5, true));

        var response = controller.login(credentials("sai"), request);

        assertEquals(HttpStatus.LOCKED, response.getStatusCode());
        verify(revocationService).revokeAllForUser(1L);
    }

    @Test
    @DisplayName("JU-11: Tài khoản đang khóa trả 423 dù đúng mật khẩu")
    void loginLockedAccount() {
        existingUser().setLocked(true);

        var response = controller.login(credentials("123456"), request);

        assertEquals(HttpStatus.LOCKED, response.getStatusCode());
        verifyNoInteractions(loginAttemptService);
    }

    @Test
    @DisplayName("JU-12: Đăng ký thiếu thông tin trả 400")
    void registerMissingFields() {
        var response = controller.register(Map.of("email", EMAIL), request);

        assertEquals(HttpStatus.BAD_REQUEST, response.getStatusCode());
        verify(userRepo, never()).save(any());
    }

    @Test
    @DisplayName("JU-13: Đăng ký trùng email trả 409")
    void registerDuplicateEmail() {
        when(userRepo.existsByEmailIgnoreCase(EMAIL)).thenReturn(true);

        var response = controller.register(Map.of(
                "fullName", "Test User", "email", EMAIL,
                "phone", "0901234567", "password", "123456"), request);

        assertEquals(HttpStatus.CONFLICT, response.getStatusCode());
        verify(userRepo, never()).save(any());
    }
}
