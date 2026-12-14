package com.carif.service;

import com.carif.entity.UserEntity;
import com.carif.repository.UserRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDateTime;

/**
 * Serializes failed login attempt counting and lock state transitions under MySQL
 * pessimistic row locks (SELECT ... FOR UPDATE) to prevent concurrent brute-force race conditions.
 */
@Service
public class LoginAttemptService {

    public record FailedLoginOutcome(
            UserEntity user,
            boolean userExists,
            boolean alreadyLocked,
            int nextAttempts,
            boolean autoLockedNow
    ) {}

    private final UserRepository userRepo;

    public LoginAttemptService(UserRepository userRepo) {
        this.userRepo = userRepo;
    }

    @Transactional
    public FailedLoginOutcome recordFailedAttempt(String email, int maxFailedLogins) {
        UserEntity user = userRepo.findByEmailForUpdate(email).orElse(null);
        if (user == null) {
            return new FailedLoginOutcome(null, false, false, 0, false);
        }
        if (user.isLocked()) {
            return new FailedLoginOutcome(user, true, true, user.getFailedLoginAttempts(), false);
        }

        // Lần khóa trước đã hết hạn -> đếm lại từ đầu
        if (user.getLockedUntil() != null && !LocalDateTime.now().isBefore(user.getLockedUntil())) {
            user.setLocked(false);
            user.setLockedUntil(null);
            user.setFailedLoginAttempts(0);
        }

        int nextAttempts = user.getFailedLoginAttempts() + 1;
        user.setFailedLoginAttempts(nextAttempts);
        boolean autoLocked = nextAttempts >= maxFailedLogins;
        if (autoLocked) {
            user.setLocked(true);
            user.setLockedUntil(LocalDateTime.now().plusMinutes(30));
        }
        UserEntity saved = userRepo.save(user);
        return new FailedLoginOutcome(saved, true, false, nextAttempts, autoLocked);
    }

    @Transactional
    public UserEntity recordLoginSuccess(Long userId, String ip) {
        UserEntity user = userRepo.findByIdForUpdate(userId)
                .orElseThrow(() -> new IllegalStateException("User not found: " + userId));
        if (user.isLocked()) {
            return user;
        }
        user.setFailedLoginAttempts(0);
        user.setLocked(false);
        user.setLockedUntil(null);
        user.setLastLoginAt(LocalDateTime.now());
        user.setLastLoginIp(SocTelemetryService.truncate(ip, 45));
        return userRepo.save(user);
    }
}
