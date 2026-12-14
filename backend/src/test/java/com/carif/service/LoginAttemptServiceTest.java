package com.carif.service;

import com.carif.entity.UserEntity;
import com.carif.repository.UserRepository;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;

import java.time.LocalDateTime;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
class LoginAttemptServiceTest {

    private static final String EMAIL = "test@carif.vn";

    @Mock UserRepository userRepo;
    @InjectMocks LoginAttemptService service;

    private UserEntity user(int attempts, boolean locked, LocalDateTime until) {
        UserEntity u = new UserEntity();
        u.setEmail(EMAIL);
        u.setFailedLoginAttempts(attempts);
        u.setLocked(locked);
        u.setLockedUntil(until);
        return u;
    }

    private void found(UserEntity u) {
        when(userRepo.findByEmailForUpdate(EMAIL)).thenReturn(Optional.of(u));
    }

    @Test
    @DisplayName("JU-01: Email không tồn tại")
    void unknownEmail() {
        when(userRepo.findByEmailForUpdate(EMAIL)).thenReturn(Optional.empty());

        assertFalse(service.recordFailedAttempt(EMAIL, 5).userExists());
        verify(userRepo, never()).save(any());
    }

    @Test
    @DisplayName("JU-02: Sai lần đầu thì đếm 1, chưa khóa")
    void firstFailure() {
        UserEntity u = user(0, false, null);
        found(u);
        when(userRepo.save(u)).thenReturn(u);

        var result = service.recordFailedAttempt(EMAIL, 5);

        assertEquals(1, result.nextAttempts());
        assertFalse(result.autoLockedNow());
        assertFalse(u.isLocked());
    }

    @Test
    @DisplayName("JU-03: Sai lần thứ 5 thì khóa 30 phút")
    void fifthFailureLocks() {
        UserEntity u = user(4, false, null);
        found(u);
        when(userRepo.save(u)).thenReturn(u);

        var result = service.recordFailedAttempt(EMAIL, 5);

        assertTrue(result.autoLockedNow());
        assertTrue(u.isLocked());
        assertTrue(u.getLockedUntil().isAfter(LocalDateTime.now().plusMinutes(29)));
    }

    @Test
    @DisplayName("JU-04: Đang bị khóa thì không đếm thêm")
    void stillLocked() {
        found(user(5, true, LocalDateTime.now().plusMinutes(10)));

        assertTrue(service.recordFailedAttempt(EMAIL, 5).alreadyLocked());
        verify(userRepo, never()).save(any());
    }

    @Test
    @DisplayName("JU-05: Hết hạn khóa thì đếm lại từ 1")
    void expiredLockRestartsCounter() {
        UserEntity u = user(5, true, LocalDateTime.now().minusMinutes(1));
        found(u);
        when(userRepo.save(u)).thenReturn(u);

        var result = service.recordFailedAttempt(EMAIL, 5);

        assertEquals(1, result.nextAttempts());
        assertFalse(u.isLocked());
    }

    @Test
    @DisplayName("JU-06: Đăng nhập đúng thì xóa bộ đếm")
    void successResetsCounter() {
        UserEntity u = user(3, false, null);
        when(userRepo.findByIdForUpdate(1L)).thenReturn(Optional.of(u));
        when(userRepo.save(u)).thenReturn(u);

        service.recordLoginSuccess(1L, "127.0.0.1");

        assertEquals(0, u.getFailedLoginAttempts());
        assertEquals("127.0.0.1", u.getLastLoginIp());
    }
}
