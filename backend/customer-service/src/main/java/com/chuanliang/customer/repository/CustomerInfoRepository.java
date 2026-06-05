package com.chuanliang.customer.repository;

import com.chuanliang.customer.entity.CustomerInfo;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;
import org.springframework.stereotype.Repository;

import java.util.Optional;

@Repository
public interface CustomerInfoRepository extends JpaRepository<CustomerInfo, Long>,
        JpaSpecificationExecutor<CustomerInfo> {

    Optional<CustomerInfo> findByCustomerNo(String customerNo);

    Optional<CustomerInfo> findByCreditCode(String creditCode);

    Optional<CustomerInfo> findByCustomsCode(String customsCode);

    Page<CustomerInfo> findByNameCnContaining(String name, Pageable pageable);
}
