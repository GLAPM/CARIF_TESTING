package com.carif.repository;

import com.carif.entity.CarModelEntity;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.Optional;

public interface CarModelRepository extends JpaRepository<CarModelEntity, Long> {
    Optional<CarModelEntity> findBySlug(String slug);
    List<CarModelEntity> findByActiveTrueOrderByIdAsc();
}
