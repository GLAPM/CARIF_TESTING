package com.carif.repository;

import com.carif.entity.VehicleInventoryEntity;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.Optional;

public interface VehicleInventoryRepository extends JpaRepository<VehicleInventoryEntity, Long> {
    Optional<VehicleInventoryEntity> findByVinNumber(String vinNumber);
    List<VehicleInventoryEntity> findAllByOrderByIdDesc();
    long countByStatus(String status);
}
