package com.chuanliang.operation.repository;

import com.chuanliang.operation.entity.CertificateRecord;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface CertificateRecordRepository extends JpaRepository<CertificateRecord, Long> {

    List<CertificateRecord> findByBusinessNo(String businessNo);
}
