package com.carif.repository;

import com.carif.entity.BrandEntity;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;

public interface BrandRepository extends JpaRepository<BrandEntity, Long> {
    Optional<BrandEntity> findBySlug(String slug);
}
