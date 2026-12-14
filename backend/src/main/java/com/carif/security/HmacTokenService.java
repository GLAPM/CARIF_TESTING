package com.carif.security;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.util.Base64;
import java.util.HexFormat;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.UUID;

@Service
public class HmacTokenService {

    private final byte[] secretBytes;
    private final long expirationMs;
    private final ObjectMapper objectMapper;

    public HmacTokenService(
            @Value("${carif.security.token-secret}") String secret,
            @Value("${carif.security.token-expiration-ms:86400000}") long expirationMs,
            ObjectMapper objectMapper) {
        this.secretBytes = secret.getBytes(StandardCharsets.UTF_8);
        this.expirationMs = expirationMs;
        this.objectMapper = objectMapper;
    }

    public String issueToken(Long userId, String email, String roleCode, String fullName) {
        return issueToken(userId, email, roleCode, fullName, "");
    }

    public String issueToken(Long userId, String email, String roleCode, String fullName, String passwordHash) {
        try {
            long now = System.currentTimeMillis();
            Map<String, Object> header = Map.of("alg", "HS256", "typ", "JWT");
            Map<String, Object> claims = new LinkedHashMap<>();
            claims.put("jti", UUID.randomUUID().toString());
            claims.put("uid", userId);
            claims.put("sub", email);
            claims.put("role", roleCode);
            claims.put("name", fullName);
            claims.put("pver", computePasswordVersion(passwordHash));
            claims.put("iat", now);
            claims.put("exp", now + expirationMs);

            String h64 = base64Url(objectMapper.writeValueAsBytes(header));
            String p64 = base64Url(objectMapper.writeValueAsBytes(claims));
            String signingInput = h64 + "." + p64;
            String sig = base64Url(hmacSha256(signingInput));
            return signingInput + "." + sig;
        } catch (Exception e) {
            throw new IllegalStateException("Cannot sign auth token", e);
        }
    }

    public String computePasswordVersion(String passwordHash) {
        try {
            byte[] mac = hmacSha256("pver:" + (passwordHash != null ? passwordHash : ""));
            return HexFormat.of().formatHex(mac).substring(0, 16);
        } catch (Exception e) {
            return "";
        }
    }

    @SuppressWarnings("unchecked")
    public Map<String, Object> verifyAndDecode(String token) {
        try {
            if (token == null || token.isBlank()) return null;
            String[] parts = token.split("\\.");
            if (parts.length != 3) return null;

            String signingInput = parts[0] + "." + parts[1];
            byte[] expectedSig = hmacSha256(signingInput);
            byte[] actualSig = Base64.getUrlDecoder().decode(parts[2]);
            if (!MessageDigest.isEqual(expectedSig, actualSig)) return null;

            byte[] payloadBytes = Base64.getUrlDecoder().decode(parts[1]);
            Map<String, Object> claims = objectMapper.readValue(payloadBytes, Map.class);
            Object expObj = claims.get("exp");
            if (!(expObj instanceof Number) || ((Number) expObj).longValue() < System.currentTimeMillis()) {
                return null;
            }
            return claims;
        } catch (Exception e) {
            return null;
        }
    }

    private byte[] hmacSha256(String data) throws Exception {
        Mac mac = Mac.getInstance("HmacSHA256");
        mac.init(new SecretKeySpec(secretBytes, "HmacSHA256"));
        return mac.doFinal(data.getBytes(StandardCharsets.UTF_8));
    }

    private String base64Url(byte[] bytes) {
        return Base64.getUrlEncoder().withoutPadding().encodeToString(bytes);
    }
}
