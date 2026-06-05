package com.chuanliang.inquiry.repository;

import com.chuanliang.inquiry.entity.InquiryDetail;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface InquiryDetailRepository extends JpaRepository<InquiryDetail, Long>,
        JpaSpecificationExecutor<InquiryDetail> {

    List<InquiryDetail> findByInquiryId(Long inquiryId);

    List<InquiryDetail> findBySupplierId(Long supplierId);

    List<InquiryDetail> findByOperatorId(Long operatorId);
}
