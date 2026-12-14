package com.carif.security;

import com.carif.entity.UserEntity;
import com.carif.repository.IpBlacklistRepository;
import com.carif.repository.UserRepository;
import com.carif.service.SocTelemetryService;
import com.carif.service.TokenRevocationService;
import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.authority.SimpleGrantedAuthority;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.stereotype.Component;
import org.springframework.web.filter.OncePerRequestFilter;

import java.io.IOException;
import java.security.MessageDigest;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.Map;

@Component
public class AuthTokenFilter extends OncePerRequestFilter {

    private final HmacTokenService tokenService;
    private final UserRepository userRepo;
    private final IpBlacklistRepository blacklistRepo;
    private final SocTelemetryService socService;
    private final TokenRevocationService revocationService;

    public AuthTokenFilter(HmacTokenService tokenService,
                           UserRepository userRepo,
                           IpBlacklistRepository blacklistRepo,
                           SocTelemetryService socService,
                           TokenRevocationService revocationService) {
        this.tokenService = tokenService;
        this.userRepo = userRepo;
        this.blacklistRepo = blacklistRepo;
        this.socService = socService;
        this.revocationService = revocationService;
    }

    @Override
    protected void doFilterInternal(HttpServletRequest request,
                                    HttpServletResponse response,
                                    FilterChain filterChain) throws ServletException, IOException {
        String ip = socService.extractClientIp(request);

        // WAF IP Blacklist gate (skip CORS preflight)
        if (!"OPTIONS".equalsIgnoreCase(request.getMethod()) && blacklistRepo.existsByIpAddressAndActiveTrue(ip)) {
            response.setStatus(HttpServletResponse.SC_FORBIDDEN);
            response.setContentType("application/json;charset=UTF-8");
            response.getWriter().write("{\"status\":403,\"error\":\"WAF_IP_BLOCKED\",\"message\":\"Địa chỉ IP của bạn đang nằm trong danh sách chặn SOC WAF.\"}");
            return;
        }

        String header = request.getHeader("Authorization");
        if (header != null && header.startsWith("Bearer ")) {
            String token = header.substring(7).trim();
            Map<String, Object> claims = tokenService.verifyAndDecode(token);
            if (claims != null && claims.get("sub") != null) {
                String jti = claims.get("jti") != null ? String.valueOf(claims.get("jti")) : null;
                Long uid = claims.get("uid") instanceof Number n ? n.longValue() : null;
                long iat = claims.get("iat") instanceof Number n ? n.longValue() : 0L;

                if (!revocationService.isTokenRevoked(jti, uid, iat)) {
                    String email = String.valueOf(claims.get("sub"));
                    UserEntity user = userRepo.findByEmailIgnoreCase(email).orElse(null);
                    if (user != null && user.isActive() && !user.isLocked()) {
                        String tokenPver = claims.get("pver") != null ? String.valueOf(claims.get("pver")) : "";
                        String currentPver = tokenService.computePasswordVersion(user.getPasswordHash());
                        boolean pverMatches = !tokenPver.isEmpty() && MessageDigest.isEqual(
                                tokenPver.getBytes(StandardCharsets.UTF_8),
                                currentPver.getBytes(StandardCharsets.UTF_8)
                        );
                        if (pverMatches) {
                            String roleCode = user.getRole().getCode();
                            UsernamePasswordAuthenticationToken auth = new UsernamePasswordAuthenticationToken(
                                    user,
                                    null,
                                    List.of(new SimpleGrantedAuthority("ROLE_" + roleCode))
                            );
                            SecurityContextHolder.getContext().setAuthentication(auth);
                        }
                    }
                }
            }
        }

        filterChain.doFilter(request, response);
    }
}
