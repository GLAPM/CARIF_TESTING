package com.carif.entity;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity
@Table(name = "ip_blacklist")
public class IpBlacklistEntity {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "ip_address", nullable = false, unique = true, length = 45)
    private String ipAddress;

    @Column(name = "reason", nullable = false, length = 255)
    private String reason;

    @Column(name = "waf_rule", nullable = false, length = 120)
    private String wafRule = "SOC Manual Block";

    @Column(name = "threat_score", nullable = false)
    private int threatScore = 90;

    @Column(name = "blocked_by")
    private Long blockedBy;

    @Column(name = "is_active", nullable = false)
    private boolean active = true;

    @Column(name = "blocked_at", nullable = false)
    private LocalDateTime blockedAt = LocalDateTime.now();

    @Column(name = "expires_at")
    private LocalDateTime expiresAt;

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public String getIpAddress() { return ipAddress; }
    public void setIpAddress(String ipAddress) { this.ipAddress = ipAddress; }
    public String getReason() { return reason; }
    public void setReason(String reason) { this.reason = reason; }
    public String getWafRule() { return wafRule; }
    public void setWafRule(String wafRule) { this.wafRule = wafRule; }
    public int getThreatScore() { return threatScore; }
    public void setThreatScore(int threatScore) { this.threatScore = threatScore; }
    public Long getBlockedBy() { return blockedBy; }
    public void setBlockedBy(Long blockedBy) { this.blockedBy = blockedBy; }
    public boolean isActive() { return active; }
    public void setActive(boolean active) { this.active = active; }
    public LocalDateTime getBlockedAt() { return blockedAt; }
    public void setBlockedAt(LocalDateTime blockedAt) { this.blockedAt = blockedAt; }
    public LocalDateTime getExpiresAt() { return expiresAt; }
    public void setExpiresAt(LocalDateTime expiresAt) { this.expiresAt = expiresAt; }
}
