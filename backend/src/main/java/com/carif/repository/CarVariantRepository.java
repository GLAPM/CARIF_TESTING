package com.carif.repository;

import com.carif.entity.CarVariantEntity;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.Optional;

public interface CarVariantRepository extends JpaRepository<CarVariantEntity, Long> {
    List<CarVariantEntity> findByCarModelIdOrderByIdAsc(Long carModelId);
    Optional<CarVariantEntity> findByVariantCode(String variantCode);
}
