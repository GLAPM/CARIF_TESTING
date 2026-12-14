package com.carif.repository;

import com.carif.entity.QuotationEntity;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface QuotationRepository extends JpaRepository<QuotationEntity, Long> {
    List<QuotationEntity> findAllByOrderByIdDesc();
    boolean existsByQuoteCode(String quoteCode);
}
