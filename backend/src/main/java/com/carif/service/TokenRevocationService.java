package com.carif.service;

import org.springframework.stereotype.Service;

import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

/**
 * In-memory JWT revocation store supporting immediate logout invalidation (per jti)
 * and user-wide revocation (e.g. account lock / password reset).
 */
@Service
public class TokenRevocationService {

    private final Map<String, Long> revokedJtiExpiryMs = new ConcurrentHashMap<>();
    private final Map<Long, Long> userRevokedBeforeMs = new ConcurrentHashMap<>();

    public void revokeToken(String jti, long expiresAtEpochMs) {
        if (jti == null || jti.isBlank()) return;
        pruneExpired();
        revokedJtiExpiryMs.put(jti, expiresAtEpochMs);
    }

    public void revokeAllForUser(Long userId) {
        if (userId == null) return;
        userRevokedBeforeMs.put(userId, System.currentTimeMillis());
    }

    public boolean isTokenRevoked(String jti, Long userId, long issuedAtEpochMs) {
        long now = System.currentTimeMillis();
        if (jti != null && !jti.isBlank()) {
            Long exp = revokedJtiExpiryMs.get(jti);
            if (exp != null) {
                if (exp >= now) {
                    return true;
                }
                revokedJtiExpiryMs.remove(jti, exp);
            }
        }
        if (userId != null) {
            Long cutoff = userRevokedBeforeMs.get(userId);
            if (cutoff != null && issuedAtEpochMs <= cutoff) {
                return true;
            }
        }
        return false;
    }

    private void pruneExpired() {
        if (revokedJtiExpiryMs.size() < 512) return;
        long now = System.currentTimeMillis();
        revokedJtiExpiryMs.entrySet().removeIf(e -> e.getValue() < now);
    }
}
