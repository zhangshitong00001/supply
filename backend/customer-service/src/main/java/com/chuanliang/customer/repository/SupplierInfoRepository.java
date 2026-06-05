package com.chuanliang.customer.repository;

import com.chuanliang.customer.entity.SupplierInfo;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;
import org.springframework.stereotype.Repository;

import java.util.Optional;

@Repository
public interface SupplierInfoRepository extends JpaRepository<SupplierInfo, Long>,
        JpaSpecificationExecutor<SupplierInfo> {

    Optional<SupplierInfo> findBySupplierNo(String supplierNo);

    Page<SupplierInfo> findBySupplierTypeContaining(String type, Pageable pageable);

    Page<SupplierInfo> findByNameCnContaining(String name, Pageable pageable);
}
