package com.carif.repository;

import com.carif.entity.AfterSalesCareEntity;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface AfterSalesCareRepository extends JpaRepository<AfterSalesCareEntity, Long> {
    List<AfterSalesCareEntity> findAllByOrderByDueDateAsc();
}
