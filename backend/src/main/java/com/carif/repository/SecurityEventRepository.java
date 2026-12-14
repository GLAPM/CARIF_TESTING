package com.carif.repository;

import com.carif.entity.SecurityEventEntity;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface SecurityEventRepository extends JpaRepository<SecurityEventEntity, Long> {
    List<SecurityEventEntity> findTop100ByOrderByCreatedAtDesc();
    List<SecurityEventEntity> findTop500ByOrderByCreatedAtDesc();
    List<SecurityEventEntity> findBySeverityOrderByCreatedAtDesc(String severity);
    long countByEventType(String eventType);
    long countByStatusIn(List<String> statuses);
}
