package com.carif.repository;

import com.carif.entity.Car3dConfigEntity;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface Car3dConfigRepository extends JpaRepository<Car3dConfigEntity, Long> {
    List<Car3dConfigEntity> findByCarModelIdOrderByIdAsc(Long carModelId);
}
