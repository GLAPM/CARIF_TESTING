package com.carif.security;

import com.carif.service.SocTelemetryService;
import com.fasterxml.jackson.databind.ObjectMapper;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.security.core.AuthenticationException;
import org.springframework.security.web.AuthenticationEntryPoint;
import org.springframework.stereotype.Component;

import java.io.IOException;
import java.util.Map;

@Component
public class CustomAuthenticationEntryPoint implements AuthenticationEntryPoint {

    private final SocTelemetryService socService;
    private final ObjectMapper objectMapper;

    public CustomAuthenticationEntryPoint(SocTelemetryService socService, ObjectMapper objectMapper) {
        this.socService = socService;
        this.objectMapper = objectMapper;
    }

    @Override
    public void commence(HttpServletRequest request,
                         HttpServletResponse response,
                         AuthenticationException authException) throws IOException {
        String ip = socService.extractClientIp(request);
        String uri = request.getRequestURI();

        if (uri != null && uri.startsWith("/api/admin")) {
            socService.logEvent(
                    null,
                    "unauthenticated",
                    "FORBIDDEN_403",
                    "T1078",
                    72,
                    "HIGH",
                    "DETECTED",
                    ip,
                    null,
                    null,
                    uri,
                    request.getHeader("User-Agent"),
                    Map.of("method", request.getMethod(), "reason", "Missing or invalid Bearer token", "httpStatus", 403),
                    "Cố gắng gọi API quản trị khi chưa xác thực SUPER_ADMIN."
            );
            response.setStatus(HttpServletResponse.SC_FORBIDDEN);
            response.setContentType("application/json;charset=UTF-8");
            response.getWriter().write(objectMapper.writeValueAsString(Map.of(
                    "status", 403,
                    "error", "FORBIDDEN",
                    "message", "Phiên quản trị không hợp lệ. Chuyển hướng về trang 403 Forbidden.",
                    "redirectUrl", "403.html",
                    "socLogged", true
            )));
            return;
        }

        response.setStatus(HttpServletResponse.SC_UNAUTHORIZED);
        response.setContentType("application/json;charset=UTF-8");
        response.getWriter().write(objectMapper.writeValueAsString(Map.of(
                "status", 401,
                "error", "UNAUTHORIZED",
                "message", "Vui lòng đăng nhập để tiếp tục."
        )));
    }
}
