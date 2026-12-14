package com.carif.repository;

import com.carif.entity.TestDriveEntity;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface TestDriveRepository extends JpaRepository<TestDriveEntity, Long> {
    List<TestDriveEntity> findAllByOrderByIdDesc();
    boolean existsByBookingCode(String bookingCode);
}
