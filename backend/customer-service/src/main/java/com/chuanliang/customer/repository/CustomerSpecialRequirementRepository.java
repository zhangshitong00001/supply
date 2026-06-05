package com.chuanliang.customer.repository;

import com.chuanliang.customer.entity.CustomerSpecialRequirement;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface CustomerSpecialRequirementRepository extends JpaRepository<CustomerSpecialRequirement, Long> {

    List<CustomerSpecialRequirement> findByCustomerId(Long customerId);
}
