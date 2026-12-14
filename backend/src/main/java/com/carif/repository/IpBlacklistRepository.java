package com.carif.repository;

import com.carif.entity.IpBlacklistEntity;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.Optional;

public interface IpBlacklistRepository extends JpaRepository<IpBlacklistEntity, Long> {
    Optional<IpBlacklistEntity> findByIpAddress(String ipAddress);
    boolean existsByIpAddressAndActiveTrue(String ipAddress);
    List<IpBlacklistEntity> findByActiveTrueOrderByBlockedAtDesc();
}
