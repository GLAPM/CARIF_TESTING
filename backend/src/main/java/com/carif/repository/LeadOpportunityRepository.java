package com.carif.repository;

import com.carif.entity.*;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface LeadOpportunityRepository extends JpaRepository<LeadOpportunityEntity, Long> {
    List<LeadOpportunityEntity> findAllByOrderByIdDesc();
}
