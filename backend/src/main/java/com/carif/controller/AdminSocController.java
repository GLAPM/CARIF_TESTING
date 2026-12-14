package com.carif.controller;

import com.carif.entity.IpBlacklistEntity;
import com.carif.entity.SecurityEventEntity;
import com.carif.entity.UserEntity;
import com.carif.repository.IpBlacklistRepository;
import com.carif.repository.SecurityEventRepository;
import com.carif.repository.UserRepository;
import com.carif.service.SocTelemetryService;
import com.carif.service.TokenRevocationService;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.security.core.Authentication;
import org.springframework.web.bind.annotation.*;

import java.time.LocalDateTime;
import java.util.*;
import java.util.stream.Collectors;

@RestController
@RequestMapping({"/api/admin/soc", "/api/admin/security"})
@PreAuthorize("hasRole('SUPER_ADMIN')")
public class AdminSocController {

    private final SecurityEventRepository eventRepo;
    private final IpBlacklistRepository blacklistRepo;
    private final UserRepository userRepo;
    private final SocTelemetryService socService;
    private final TokenRevocationService revocationService;

    public AdminSocController(SecurityEventRepository eventRepo,
                              IpBlacklistRepository blacklistRepo,
                              UserRepository userRepo,
                              SocTelemetryService socService,
                              TokenRevocationService revocationService) {
        this.eventRepo = eventRepo;
        this.blacklistRepo = blacklistRepo;
        this.userRepo = userRepo;
        this.socService = socService;
        this.revocationService = revocationService;
    }

    @GetMapping("/overview")
    public Map<String, Object> socOverview() {
        List<SecurityEventEntity> rawEvents = eventRepo.findTop500ByOrderByCreatedAtDesc();
        List<IpBlacklistEntity> blacklist = blacklistRepo.findByActiveTrueOrderByBlockedAtDesc();
        List<UserEntity> users = userRepo.findAll();
        Map<Long, UserEntity> userMap = buildUserMap(users);

        List<Map<String, Object>> events = rawEvents.stream()
                .map(ev -> toEventDto(ev, userMap))
                .toList();

        int maxThreatScore = rawEvents.stream().mapToInt(SecurityEventEntity::getThreatScore).max().orElse(0);
        int avgThreatScore = rawEvents.isEmpty() ? 0
                : (int) Math.round(rawEvents.stream().mapToInt(SecurityEventEntity::getThreatScore).average().orElse(0));

        Map<String, Long> severityBreakdown = new LinkedHashMap<>();
        severityBreakdown.put("CRITICAL", rawEvents.stream().filter(e -> "CRITICAL".equalsIgnoreCase(e.getSeverity())).count());
        severityBreakdown.put("HIGH", rawEvents.stream().filter(e -> "HIGH".equalsIgnoreCase(e.getSeverity())).count());
        severityBreakdown.put("MEDIUM", rawEvents.stream().filter(e -> "MEDIUM".equalsIgnoreCase(e.getSeverity())).count());
        severityBreakdown.put("LOW", rawEvents.stream().filter(e -> "LOW".equalsIgnoreCase(e.getSeverity())).count());
        severityBreakdown.put("INFO", rawEvents.stream().filter(e -> "INFO".equalsIgnoreCase(e.getSeverity())).count());

        Map<String, Object> result = new LinkedHashMap<>();
        result.put("totalEvents", rawEvents.size());
        result.put("openIncidents", eventRepo.countByStatusIn(List.of("DETECTED", "INVESTIGATING", "UNDER_INVESTIGATION")));
        result.put("bruteForceEvents", eventRepo.countByEventType("BRUTE_FORCE") + eventRepo.countByEventType("ACCOUNT_LOCKED"));
        result.put("injectionEvents", eventRepo.countByEventType("SQL_INJECTION") + eventRepo.countByEventType("XSS_ATTEMPT"));
        result.put("forbidden403Events", eventRepo.countByEventType("FORBIDDEN_403"));
        result.put("lockedAccountsCount", users.stream().filter(UserEntity::isLocked).count());
        result.put("activeBlacklistCount", blacklist.size());
        result.put("maxThreatScore", maxThreatScore);
        result.put("avgThreatScore", avgThreatScore);
        result.put("severityBreakdown", severityBreakdown);
        result.put("events", events);
        result.put("blacklist", blacklist);
        result.put("accounts", users);
        return result;
    }

    @GetMapping("/events")
    public List<Map<String, Object>> listEvents(
            @RequestParam(required = false) String timeRange,
            @RequestParam(required = false) String severity,
            @RequestParam(required = false) String alert,
            @RequestParam(required = false) String assignee,
            @RequestParam(required = false) String status) {

        List<SecurityEventEntity> events = eventRepo.findTop500ByOrderByCreatedAtDesc();
        Map<Long, UserEntity> userMap = buildUserMap(userRepo.findAll());

        LocalDateTime cutoff = resolveCutoff(timeRange);
        Set<String> sevFilter = parseUpperSet(severity);
        Set<String> alertFilter = parseUpperSet(alert);
        Set<String> statusFilter = parseUpperSet(status);
        String assigneeNorm = assignee != null ? assignee.trim() : "";

        return events.stream()
                .filter(ev -> cutoff == null || (ev.getCreatedAt() != null && !ev.getCreatedAt().isBefore(cutoff)))
                .filter(ev -> sevFilter.isEmpty() || sevFilter.contains(safeUpper(ev.getSeverity())))
                .filter(ev -> alertFilter.isEmpty() || alertFilter.contains(safeUpper(ev.getEventType())))
                .filter(ev -> statusFilter.isEmpty() || statusFilter.contains(safeUpper(ev.getStatus())))
                .filter(ev -> matchesAssignee(ev, userMap, assigneeNorm))
                .map(ev -> toEventDto(ev, userMap))
                .toList();
    }

    @GetMapping("/events/{id}")
    public ResponseEntity<Map<String, Object>> getEventDetail(@PathVariable Long id) {
        SecurityEventEntity ev = eventRepo.findById(id).orElse(null);
        if (ev == null) return ResponseEntity.notFound().build();
        Map<Long, UserEntity> userMap = buildUserMap(userRepo.findAll());
        return ResponseEntity.ok(toEventDto(ev, userMap));
    }

    @PatchMapping("/events/{id}/status")
    public ResponseEntity<?> updateEventStatus(@PathVariable Long id,
                                               @RequestBody Map<String, Object> body,
                                               Authentication auth) {
        SecurityEventEntity ev = eventRepo.findById(id).orElse(null);
        if (ev == null) return ResponseEntity.notFound().build();

        UserEntity actor = auth != null && auth.getPrincipal() instanceof UserEntity u ? u : null;
        applyEventMutation(ev, body, actor);
        SecurityEventEntity saved = eventRepo.save(ev);
        Map<Long, UserEntity> userMap = buildUserMap(userRepo.findAll());
        return ResponseEntity.ok(toEventDto(saved, userMap));
    }

    @PatchMapping("/events/bulk")
    public ResponseEntity<?> bulkUpdateEvents(@RequestBody Map<String, Object> body, Authentication auth) {
        Object rawIds = body.get("ids");
        if (!(rawIds instanceof List<?> idList) || idList.isEmpty()) {
            return ResponseEntity.badRequest().body(Map.of("message", "Vui lòng chọn ít nhất 1 sự kiện để cập nhật."));
        }

        List<Long> ids = new ArrayList<>();
        for (Object item : idList) {
            if (item instanceof Number n) {
                ids.add(n.longValue());
            } else if (item != null) {
                try {
                    ids.add(Long.parseLong(String.valueOf(item)));
                } catch (NumberFormatException ignored) {}
            }
        }
        if (ids.isEmpty()) {
            return ResponseEntity.badRequest().body(Map.of("message", "Danh sách ID sự kiện không hợp lệ."));
        }

        UserEntity actor = auth != null && auth.getPrincipal() instanceof UserEntity u ? u : null;
        List<SecurityEventEntity> targets = eventRepo.findAllById(ids);
        for (SecurityEventEntity ev : targets) {
            applyEventMutation(ev, body, actor);
        }
        List<SecurityEventEntity> savedList = eventRepo.saveAll(targets);
        Map<Long, UserEntity> userMap = buildUserMap(userRepo.findAll());
        List<Map<String, Object>> dtos = savedList.stream()
                .map(ev -> toEventDto(ev, userMap))
                .toList();

        return ResponseEntity.ok(Map.of(
                "updatedCount", dtos.size(),
                "events", dtos
        ));
    }

    @PostMapping("/accounts/{email}/lock")
    public ResponseEntity<?> lockAccount(@PathVariable String email, Authentication auth) {
        UserEntity user = userRepo.findByEmailIgnoreCase(email).orElse(null);
        if (user == null) return ResponseEntity.notFound().build();

        UserEntity admin = auth != null && auth.getPrincipal() instanceof UserEntity u ? u : null;
        user.setLocked(true);
        user.setLockedUntil(LocalDateTime.now().plusHours(24));
        userRepo.save(user);
        revocationService.revokeAllForUser(user.getId());

        socService.logEvent(user.getId(), user.getEmail(), "ACCOUNT_LOCKED", "T1078", 85, "HIGH", "CONTAINED",
                user.getLastLoginIp() != null ? user.getLastLoginIp() : "127.0.0.1", null, null,
                "/api/admin/soc/accounts/" + email + "/lock", "CAR:IF SOC SIEM Console",
                Map.of("actionBy", admin != null ? admin.getEmail() : "SUPER_ADMIN"),
                "Khóa tài khoản chủ động từ SOC SIEM Console.");

        return ResponseEntity.ok(Map.of("locked", true, "email", user.getEmail()));
    }

    @PostMapping("/accounts/{email}/unlock")
    public ResponseEntity<?> unlockAccount(@PathVariable String email, Authentication auth) {
        UserEntity user = userRepo.findByEmailIgnoreCase(email).orElse(null);
        if (user == null) return ResponseEntity.notFound().build();

        UserEntity admin = auth != null && auth.getPrincipal() instanceof UserEntity u ? u : null;
        user.setLocked(false);
        user.setFailedLoginAttempts(0);
        user.setLockedUntil(null);
        userRepo.save(user);

        socService.logEvent(user.getId(), user.getEmail(), "ACCOUNT_UNLOCKED", "T1078", 10, "INFO", "RESOLVED",
                "127.0.0.1", null, null,
                "/api/admin/soc/accounts/" + email + "/unlock", "CAR:IF SOC SIEM Console",
                Map.of("actionBy", admin != null ? admin.getEmail() : "SUPER_ADMIN"),
                "Mở khóa tài khoản và reset failed_login_attempts = 0.");

        return ResponseEntity.ok(Map.of("locked", false, "email", user.getEmail()));
    }

    @PostMapping("/accounts/unlock-all")
    public Map<String, Object> unlockAllAccounts() {
        List<UserEntity> users = userRepo.findAll();
        int count = 0;
        for (UserEntity u : users) {
            if (u.isLocked() || u.getFailedLoginAttempts() > 0) {
                u.setLocked(false);
                u.setFailedLoginAttempts(0);
                u.setLockedUntil(null);
                userRepo.save(u);
                count++;
            }
        }
        return Map.of("unlockedCount", count);
    }

    @PostMapping("/blacklist")
    public ResponseEntity<?> addBlacklist(@RequestBody Map<String, String> body, Authentication auth) {
        String ip = body.getOrDefault("ipAddress", "").trim();
        if (ip.isBlank()) {
            return ResponseEntity.badRequest().body(Map.of("message", "IP không hợp lệ."));
        }
        UserEntity admin = auth != null && auth.getPrincipal() instanceof UserEntity u ? u : null;
        String reason = body.getOrDefault("reason", "Chặn thủ công từ SOC SIEM");
        String wafRule = body.getOrDefault("wafRule", "SOC Manual Drop");
        socService.autoBlacklistIp(ip, reason, wafRule, 90, admin != null ? admin.getId() : null);

        socService.logEvent(admin != null ? admin.getId() : null,
                admin != null ? admin.getEmail() : "SUPER_ADMIN",
                "IP_BLOCKED", "T1190", 90, "HIGH", "CONTAINED",
                ip, null, null, "/api/admin/soc/blacklist", "CAR:IF SOC WAF",
                Map.of("wafRule", wafRule, "reason", reason),
                "Đã thêm IP vào tường lửa WAF.");

        return ResponseEntity.ok(Map.of("blocked", true, "ipAddress", ip));
    }

    @DeleteMapping("/blacklist/{ip}")
    public ResponseEntity<?> removeBlacklist(@PathVariable String ip) {
        IpBlacklistEntity entry = blacklistRepo.findByIpAddress(ip).orElse(null);
        if (entry == null) return ResponseEntity.notFound().build();
        entry.setActive(false);
        blacklistRepo.save(entry);
        return ResponseEntity.ok(Map.of("unblocked", true, "ipAddress", ip));
    }

    private void applyEventMutation(SecurityEventEntity ev, Map<String, Object> body, UserEntity actor) {
        if (body.get("status") != null && !String.valueOf(body.get("status")).isBlank()) {
            String newStatus = SocTelemetryService.truncate(String.valueOf(body.get("status")).trim().toUpperCase(), 25);
            ev.setStatus(newStatus);
            if ("CONTAINED".equals(newStatus) || "RESOLVED".equals(newStatus) || "FALSE_POSITIVE".equals(newStatus)) {
                ev.setResolvedAt(LocalDateTime.now());
            } else {
                ev.setResolvedAt(null);
            }
        }
        if (Boolean.TRUE.equals(body.get("unassign"))) {
            ev.setResolvedBy(null);
        } else if (body.containsKey("assigneeId") && body.get("assigneeId") != null && !String.valueOf(body.get("assigneeId")).isBlank()) {
            try {
                long aid = Long.parseLong(String.valueOf(body.get("assigneeId")));
                ev.setResolvedBy(aid > 0 ? aid : null);
            } catch (NumberFormatException ignored) {}
        } else if (actor != null && ev.getResolvedBy() == null && body.get("status") != null) {
            ev.setResolvedBy(actor.getId());
        }
        if (body.containsKey("resolutionNote") && body.get("resolutionNote") != null) {
            ev.setResolutionNote(String.valueOf(body.get("resolutionNote")));
        }
    }

    private static Map<Long, UserEntity> buildUserMap(List<UserEntity> users) {
        Map<Long, UserEntity> map = new HashMap<>();
        for (UserEntity u : users) {
            if (u.getId() != null) map.put(u.getId(), u);
        }
        return map;
    }

    private static Map<String, Object> toEventDto(SecurityEventEntity ev, Map<Long, UserEntity> userMap) {
        UserEntity assignee = ev.getResolvedBy() != null ? userMap.get(ev.getResolvedBy()) : null;
        String assigneeName = assignee != null ? assignee.getFullName() : "Unassigned";

        Map<String, Object> dto = new LinkedHashMap<>();
        dto.put("id", ev.getId());
        dto.put("eventCode", ev.getEventCode());
        dto.put("userId", ev.getUserId());
        dto.put("actorEmail", ev.getActorEmail());
        dto.put("eventType", ev.getEventType());
        dto.put("mitreTechnique", ev.getMitreTechnique());
        dto.put("threatScore", ev.getThreatScore());
        dto.put("severity", ev.getSeverity());
        dto.put("status", ev.getStatus());
        dto.put("ipAddress", ev.getIpAddress());
        dto.put("geoLocation", ev.getGeoLocation());
        dto.put("ispAsn", ev.getIspAsn());
        dto.put("endpoint", ev.getEndpoint());
        dto.put("userAgent", ev.getUserAgent());
        dto.put("rawPayload", ev.getRawPayload());
        dto.put("resolutionNote", ev.getResolutionNote());
        dto.put("resolvedBy", ev.getResolvedBy());
        dto.put("assigneeId", ev.getResolvedBy());
        dto.put("assigneeName", assigneeName);
        dto.put("assigneeEmail", assignee != null ? assignee.getEmail() : null);
        dto.put("createdAt", ev.getCreatedAt());
        dto.put("resolvedAt", ev.getResolvedAt());
        return dto;
    }

    private static LocalDateTime resolveCutoff(String timeRange) {
        if (timeRange == null || timeRange.isBlank() || "all".equalsIgnoreCase(timeRange)) {
            return null;
        }
        LocalDateTime now = LocalDateTime.now();
        return switch (timeRange.trim().toLowerCase()) {
            case "1h" -> now.minusHours(1);
            case "24h" -> now.minusHours(24);
            case "7d" -> now.minusDays(7);
            default -> null;
        };
    }

    private static Set<String> parseUpperSet(String csv) {
        if (csv == null || csv.isBlank() || "ALL".equalsIgnoreCase(csv.trim())) {
            return Collections.emptySet();
        }
        return Arrays.stream(csv.split(","))
                .map(String::trim)
                .filter(s -> !s.isEmpty() && !"ALL".equalsIgnoreCase(s))
                .map(String::toUpperCase)
                .collect(Collectors.toSet());
    }

    private static String safeUpper(String s) {
        return s != null ? s.trim().toUpperCase() : "";
    }

    private static boolean matchesAssignee(SecurityEventEntity ev, Map<Long, UserEntity> userMap, String filter) {
        if (filter.isEmpty() || "ALL".equalsIgnoreCase(filter)) return true;
        if ("UNASSIGNED".equalsIgnoreCase(filter)) return ev.getResolvedBy() == null;
        if ("ASSIGNED".equalsIgnoreCase(filter)) return ev.getResolvedBy() != null;
        UserEntity u = ev.getResolvedBy() != null ? userMap.get(ev.getResolvedBy()) : null;
        String idStr = ev.getResolvedBy() != null ? String.valueOf(ev.getResolvedBy()) : "";
        String name = u != null && u.getFullName() != null ? u.getFullName() : "";
        String email = u != null && u.getEmail() != null ? u.getEmail() : "";
        return filter.equals(idStr)
                || name.toLowerCase().contains(filter.toLowerCase())
                || email.toLowerCase().contains(filter.toLowerCase());
    }
}
