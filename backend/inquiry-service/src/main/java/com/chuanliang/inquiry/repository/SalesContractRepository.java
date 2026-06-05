package com.chuanliang.inquiry.repository;

import com.chuanliang.inquiry.entity.SalesContract;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;
import org.springframework.stereotype.Repository;

import java.util.Optional;

@Repository
public interface SalesContractRepository extends JpaRepository<SalesContract, Long>,
        JpaSpecificationExecutor<SalesContract> {

    Optional<SalesContract> findByContractNo(String contractNo);

    Page<SalesContract> findByCustomerId(Long customerId, Pageable pageable);

    Page<SalesContract> findByStatus(String status, Pageable pageable);

    Page<SalesContract> findByCustomerIdAndStatus(Long customerId, String status, Pageable pageable);
}
