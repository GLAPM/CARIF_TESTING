package com.carif.security;

import com.carif.entity.UserEntity;
import com.carif.service.SocTelemetryService;
import com.fasterxml.jackson.databind.ObjectMapper;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.security.web.access.AccessDeniedHandler;
import org.springframework.stereotype.Component;

import java.io.IOException;
import java.util.LinkedHashMap;
import java.util.Map;

@Component
public class CustomAccessDeniedHandler implements AccessDeniedHandler {

    private final SocTelemetryService socService;
    private final ObjectMapper objectMapper;

    public CustomAccessDeniedHandler(SocTelemetryService socService, ObjectMapper objectMapper) {
        this.socService = socService;
        this.objectMapper = objectMapper;
    }

    @Override
    public void handle(HttpServletRequest request,
                       HttpServletResponse response,
                       AccessDeniedException accessDeniedException) throws IOException {
        Authentication auth = SecurityContextHolder.getContext().getAuthentication();
        Long uid = null;
        String email = "anonymous";
        String roleCode = "NONE";

        if (auth != null && auth.getPrincipal() instanceof UserEntity user) {
            uid = user.getId();
            email = user.getEmail();
            roleCode = user.getRole() != null ? user.getRole().getCode() : "CUSTOMER";
        }

        String ip = socService.extractClientIp(request);
        Map<String, Object> meta = new LinkedHashMap<>();
        meta.put("method", request.getMethod());
        meta.put("role", roleCode);
        meta.put("requiredRole", "SUPER_ADMIN");
        meta.put("httpStatus", 403);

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
                request.getRequestURI(),
                request.getHeader("User-Agent"),
                meta,
                "Truy cập trái phép khu vực quản trị bị chặn tự động (HTTP 403 Forbidden)."
        );

        response.setStatus(HttpServletResponse.SC_FORBIDDEN);
        response.setContentType("application/json;charset=UTF-8");
        Map<String, Object> body = Map.of(
                "status", 403,
                "error", "FORBIDDEN",
                "message", "Truy cập bị từ chối (HTTP 403): Tài khoản quyền " + roleCode + " không được phép truy cập endpoint này.",
                "redirectUrl", "403.html",
                "socLogged", true
        );
        response.getWriter().write(objectMapper.writeValueAsString(body));
    }
}
