package com.chuanliang.inquiry.repository;

import com.chuanliang.inquiry.entity.Quotation;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;
import org.springframework.stereotype.Repository;

import java.util.Optional;

@Repository
public interface QuotationRepository extends JpaRepository<Quotation, Long>,
        JpaSpecificationExecutor<Quotation> {

    Optional<Quotation> findByQuotationNo(String quotationNo);

    Page<Quotation> findByCustomerId(Long customerId, Pageable pageable);

    Page<Quotation> findByStatus(String status, Pageable pageable);

    Page<Quotation> findByCustomerIdAndStatus(Long customerId, String status, Pageable pageable);
}
