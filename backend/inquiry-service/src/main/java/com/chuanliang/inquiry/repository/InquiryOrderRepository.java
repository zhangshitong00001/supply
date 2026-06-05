package com.chuanliang.inquiry.repository;

import com.chuanliang.inquiry.entity.InquiryOrder;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;
import org.springframework.stereotype.Repository;

import java.util.Optional;

@Repository
public interface InquiryOrderRepository extends JpaRepository<InquiryOrder, Long>,
        JpaSpecificationExecutor<InquiryOrder> {

    Optional<InquiryOrder> findByInquiryNo(String inquiryNo);

    Page<InquiryOrder> findByCustomerId(Long customerId, Pageable pageable);

    Page<InquiryOrder> findByStatus(String status, Pageable pageable);

    Page<InquiryOrder> findByCustomerIdAndStatus(Long customerId, String status, Pageable pageable);
}
