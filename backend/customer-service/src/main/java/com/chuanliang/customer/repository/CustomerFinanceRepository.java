package com.chuanliang.customer.repository;

import com.chuanliang.customer.entity.CustomerFinance;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.Optional;

@Repository
public interface CustomerFinanceRepository extends JpaRepository<CustomerFinance, Long> {

    Optional<CustomerFinance> findByCustomerId(Long customerId);
}
