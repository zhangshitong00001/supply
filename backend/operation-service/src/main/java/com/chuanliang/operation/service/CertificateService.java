package com.chuanliang.operation.service;

import com.chuanliang.operation.entity.CertificateRecord;
import com.chuanliang.operation.repository.CertificateRecordRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
@Slf4j
@RequiredArgsConstructor
@Transactional
public class CertificateService {

    private final CertificateRecordRepository certificateRecordRepository;

    public CertificateRecord createCertificate(CertificateRecord record) {
        log.info("Creating certificate record for businessNo={}", record.getBusinessNo());
        return certificateRecordRepository.save(record);
    }

    @Transactional(readOnly = true)
    public List<CertificateRecord> getCertificatesByBusinessNo(String businessNo) {
        return certificateRecordRepository.findByBusinessNo(businessNo);
    }
}
