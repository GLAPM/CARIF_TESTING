package com.carif.service;

import com.carif.entity.IpBlacklistEntity;
import com.carif.entity.SecurityEventEntity;
import com.carif.repository.IpBlacklistRepository;
import com.carif.repository.SecurityEventRepository;
import com.fasterxml.jackson.databind.ObjectMapper;
import jakarta.servlet.http.HttpServletRequest;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import java.time.LocalDateTime;
import java.util.Arrays;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.ThreadLocalRandom;
import java.util.regex.Pattern;
import java.util.stream.Collectors;

@Service
public class SocTelemetryService {

    private static final int MAX_EVENT_CODE_LEN = 40;
    private static final int MAX_ACTOR_EMAIL_LEN = 150;
    private static final int MAX_EVENT_TYPE_LEN = 40;
    private static final int MAX_MITRE_LEN = 50;
    private static final int MAX_SEVERITY_LEN = 20;
    private static final int MAX_STATUS_LEN = 25;
    private static final int MAX_IP_LEN = 45;
    private static final int MAX_GEO_LEN = 150;
    private static final int MAX_ISP_LEN = 150;
    private static final int MAX_ENDPOINT_LEN = 255;
    private static final int MAX_USER_AGENT_LEN = 500;
    private static final int MAX_BLACKLIST_REASON_LEN = 255;
    private static final int MAX_WAF_RULE_LEN = 120;
    private static final int MAX_METADATA_VALUE_LEN = 500;

    private static final Pattern SQLI_EMAIL_PATTERN = Pattern.compile(
            "('|--|/\\*|\\*/|;|\"|\\b(?:or|and)\\b\\s+['\"\\w()]*\\s*=\\s*['\"\\w()]*|" +
            "\\bunion\\s+(?:all\\s+)?select\\b|\\bsleep\\s*\\(|\\bbenchmark\\s*\\(|" +
            "\\bwaitfor\\s+delay\\b|\\bpg_sleep\\s*\\(|\\binformation_schema\\b|" +
            "\\bextractvalue\\s*\\(|\\bupdatexml\\s*\\(|\\bdrop\\s+table\\b|\\bxp_cmdshell\\b)",
            Pattern.CASE_INSENSITIVE
    );

    private static final Pattern SQLI_PASSWORD_PATTERN = Pattern.compile(
            "('--|\"--|'\\s*(?:or|and)\\b|'='|''=''|/\\*|\\*/|\\b(?:or|and)\\b\\s+['\"\\w()]+\\s*=\\s*['\"\\w()]+|" +
            "\\bunion\\s+(?:all\\s+)?select\\b|\\bsleep\\s*\\(|\\bbenchmark\\s*\\(|" +
            "\\bwaitfor\\s+delay\\b|\\bpg_sleep\\s*\\(|\\binformation_schema\\b|\\bdrop\\s+table\\b|\\bxp_cmdshell\\b)",
            Pattern.CASE_INSENSITIVE
    );

    private static final Pattern XSS_PATTERN = Pattern.compile(
            "(<\\s*/?\\s*(?:script|img|svg|iframe|object|embed|body)\\b|" +
            "\\bon(?:error|load|focus|mouseover|click|toggle|animationstart)\\s*=|" +
            "javascript\\s*:|\\balert\\s*\\(|document\\.cookie)",
            Pattern.CASE_INSENSITIVE
    );

    public record AttackDetection(
            String eventType,
            String mitreTechnique,
            int threatScore,
            String severity,
            String signature
    ) {}

    private final SecurityEventRepository eventRepo;
    private final IpBlacklistRepository blacklistRepo;
    private final ObjectMapper objectMapper;
    private final boolean trustForwardedHeaders;
    private final boolean trustPrivateProxies;
    private final Set<String> trustedProxies;

    public SocTelemetryService(SecurityEventRepository eventRepo,
                               IpBlacklistRepository blacklistRepo,
                               ObjectMapper objectMapper,
                               @Value("${carif.security.trust-forwarded-headers:false}") boolean trustForwardedHeaders,
                               @Value("${carif.security.trust-private-proxies:false}") boolean trustPrivateProxies,
                               @Value("${carif.security.trusted-proxies:127.0.0.1,0:0:0:0:0:0:0:1,::1}") String trustedProxiesCsv) {
        this.eventRepo = eventRepo;
        this.blacklistRepo = blacklistRepo;
        this.objectMapper = objectMapper;
        this.trustForwardedHeaders = trustForwardedHeaders;
        this.trustPrivateProxies = trustPrivateProxies;
        this.trustedProxies = Arrays.stream((trustedProxiesCsv != null ? trustedProxiesCsv : "").split(","))
                .map(String::trim)
                .filter(s -> !s.isEmpty())
                .collect(Collectors.toSet());
    }

    public static String truncate(String value, int maxLen) {
        if (value == null || maxLen <= 0) return value;
        return value.length() <= maxLen ? value : value.substring(0, maxLen);
    }

    public AttackDetection detectAuthAttack(String emailInput, String passwordInput) {
        String email = emailInput != null ? emailInput : "";
        String password = passwordInput != null ? passwordInput : "";

        // Ưu tiên phát hiện SQL Injection trước vì mức độ đe dọa ứng dụng & CSDL cao (MITRE T1190)
        if (SQLI_EMAIL_PATTERN.matcher(email).find() || SQLI_PASSWORD_PATTERN.matcher(password).find()) {
            return new AttackDetection(
                    "SQL_INJECTION",
                    "T1190",
                    88,
                    "HIGH",
                    "SQL Injection signature detected in authentication payload"
            );
        }
        if (XSS_PATTERN.matcher(email).find() || XSS_PATTERN.matcher(password).find()) {
            return new AttackDetection(
                    "XSS_ATTEMPT",
                    "T1190",
                    84,
                    "HIGH",
                    "XSS payload detected in authentication input"
            );
        }
        return null;
    }

    public SecurityEventEntity logEvent(
            Long userId,
            String actorEmail,
            String eventType,
            String mitreTechnique,
            int threatScore,
            String severity,
            String status,
            String ipAddress,
            String geoLocation,
            String ispAsn,
            String endpoint,
            String userAgent,
            Map<String, Object> metadata,
            String resolutionNote) {
        String safeIp = truncate(ipAddress != null && !ipAddress.isBlank() ? ipAddress : "127.0.0.1", MAX_IP_LEN);
        String resolvedGeo = geoLocation != null ? geoLocation : resolveGeo(safeIp);
        String resolvedIsp = ispAsn != null ? ispAsn : resolveIsp(safeIp);

        SecurityEventEntity ev = new SecurityEventEntity();
        ev.setEventCode(truncate("SEC-" + LocalDateTime.now().getYear() + "-" +
                String.format("%04d", ThreadLocalRandom.current().nextInt(1000, 9999)), MAX_EVENT_CODE_LEN));
        ev.setUserId(userId);
        ev.setActorEmail(truncate(actorEmail != null && !actorEmail.isBlank() ? actorEmail : "anonymous", MAX_ACTOR_EMAIL_LEN));
        ev.setEventType(truncate(eventType != null ? eventType : "UNKNOWN_EVENT", MAX_EVENT_TYPE_LEN));
        ev.setMitreTechnique(truncate(mitreTechnique != null ? mitreTechnique : "T1078", MAX_MITRE_LEN));
        ev.setThreatScore(Math.max(0, Math.min(100, threatScore)));
        ev.setSeverity(truncate(severity != null ? severity : "MEDIUM", MAX_SEVERITY_LEN));
        ev.setStatus(truncate(status != null ? status : "DETECTED", MAX_STATUS_LEN));
        ev.setIpAddress(safeIp);
        ev.setGeoLocation(truncate(resolvedGeo, MAX_GEO_LEN));
        ev.setIspAsn(truncate(resolvedIsp, MAX_ISP_LEN));
        ev.setEndpoint(truncate(endpoint != null && !endpoint.isBlank() ? endpoint : "/unknown", MAX_ENDPOINT_LEN));
        ev.setUserAgent(truncate(userAgent != null && !userAgent.isBlank() ? userAgent : "Unknown Agent", MAX_USER_AGENT_LEN));
        ev.setRawPayload(sanitizePayload(metadata));
        ev.setResolutionNote(resolutionNote);
        ev.setCreatedAt(LocalDateTime.now());
        if ("RESOLVED".equals(status) || "CONTAINED".equals(status)) {
            ev.setResolvedAt(LocalDateTime.now());
        }
        return eventRepo.save(ev);
    }

    public void autoBlacklistIp(String ipAddress, String reason, String wafRule, int threatScore, Long adminId) {
        if (ipAddress == null || ipAddress.isBlank() || "127.0.0.1".equals(ipAddress) || "0:0:0:0:0:0:0:1".equals(ipAddress)) {
            return;
        }
        String safeIp = truncate(ipAddress.trim(), MAX_IP_LEN);
        IpBlacklistEntity entry = blacklistRepo.findByIpAddress(safeIp).orElseGet(IpBlacklistEntity::new);
        entry.setIpAddress(safeIp);
        entry.setReason(truncate(reason != null ? reason : "SOC Auto-Ban", MAX_BLACKLIST_REASON_LEN));
        entry.setWafRule(truncate(wafRule != null ? wafRule : "SOC WAF Rule", MAX_WAF_RULE_LEN));
        entry.setThreatScore(threatScore);
        entry.setBlockedBy(adminId);
        entry.setActive(true);
        entry.setBlockedAt(LocalDateTime.now());
        blacklistRepo.save(entry);
    }

    public String extractClientIp(HttpServletRequest request) {
        String rawRemote = request.getRemoteAddr();
        String remote = normalizeIp(rawRemote);

        // Chỉ tin X-Forwarded-For / X-Real-IP khi bật cấu hình proxy tin cậy VÀ kết nối TCP thực sự đến từ trusted proxy.
        // Nếu không bật, bỏ qua hoàn toàn header để chống giả mạo X-Forwarded-For: 127.0.0.1 né WAF Blacklist.
        if (trustForwardedHeaders && isTrustedImmediatePeer(rawRemote, remote)) {
            String xf = request.getHeader("X-Forwarded-For");
            if (xf != null && !xf.isBlank()) {
                String[] hops = xf.split(",");
                // Duyệt từ phải sang trái để lấy hop gần nhất không phải trusted proxy
                for (int i = hops.length - 1; i >= 0; i--) {
                    String candidate = normalizeIp(hops[i].trim());
                    if (!candidate.isEmpty() && !trustedProxies.contains(candidate) && !"127.0.0.1".equals(candidate)) {
                        return candidate;
                    }
                }
            }
            String realIp = request.getHeader("X-Real-IP");
            if (realIp != null && !realIp.isBlank()) {
                String candidate = normalizeIp(realIp.trim());
                if (!candidate.isEmpty() && !trustedProxies.contains(candidate) && !"127.0.0.1".equals(candidate)) {
                    return candidate;
                }
            }
        }
        return remote;
    }

    private boolean isTrustedImmediatePeer(String rawRemote, String remote) {
        if (trustedProxies.contains(rawRemote) || trustedProxies.contains(remote)) {
            return true;
        }
        return trustPrivateProxies && isPrivateLan(remote);
    }

    private static boolean isPrivateLan(String ip) {
        if (ip == null || ip.isBlank()) return false;
        if ("127.0.0.1".equals(ip)) return true;
        if (ip.startsWith("10.") || ip.startsWith("192.168.")) return true;
        if (ip.startsWith("172.")) {
            String[] parts = ip.split("\\.");
            if (parts.length >= 2) {
                try {
                    int second = Integer.parseInt(parts[1]);
                    return second >= 16 && second <= 31;
                } catch (NumberFormatException ignored) {
                    return false;
                }
            }
        }
        return false;
    }

    private static String normalizeIp(String ip) {
        if (ip == null || ip.isBlank()) return "127.0.0.1";
        String clean = ip.trim();
        return ("0:0:0:0:0:0:0:1".equals(clean) || "::1".equals(clean)) ? "127.0.0.1" : clean;
    }

    public String resolveGeo(String ip) {
        if (ip == null || "127.0.0.1".equals(ip) || ip.startsWith("192.168.") || ip.startsWith("10.")) {
            return "Localhost / Mạng Nội Bộ CAR:IF";
        }
        if (ip.startsWith("185.220.")) return "Frankfurt, Đức (Tor Exit Node)";
        if (ip.startsWith("194.26.")) return "Moscow, Russia (VPS Node)";
        if (ip.startsWith("14.") || ip.startsWith("113.") || ip.startsWith("118.") || ip.startsWith("42.")) {
            return "Việt Nam (TP.HCM / Hà Nội)";
        }
        return "External Gateway (" + ip + ")";
    }

    public String resolveIsp(String ip) {
        if (ip == null || "127.0.0.1".equals(ip)) return "Loopback Interface";
        if (ip.startsWith("185.220.")) return "AS205100 F3 Netze e.V.";
        if (ip.startsWith("14.") || ip.startsWith("113.")) return "AS7552 Viettel Telecom";
        if (ip.startsWith("118.")) return "AS18403 FPT Telecom";
        return "Public Transit ASN";
    }

    private String sanitizePayload(Map<String, Object> raw) {
        if (raw == null || raw.isEmpty()) return "{}";
        Map<String, Object> safe = new LinkedHashMap<>();
        for (Map.Entry<String, Object> e : raw.entrySet()) {
            String k = e.getKey().toLowerCase();
            if (k.contains("password") || k.contains("secret") || k.contains("token")) {
                safe.put(e.getKey(), "[REDACTED]");
            } else if (e.getValue() instanceof String sVal) {
                safe.put(e.getKey(), truncate(sVal, MAX_METADATA_VALUE_LEN));
            } else {
                safe.put(e.getKey(), e.getValue());
            }
        }
        try {
            return objectMapper.writeValueAsString(safe);
        } catch (Exception ex) {
            return "{}";
        }
    }
}
