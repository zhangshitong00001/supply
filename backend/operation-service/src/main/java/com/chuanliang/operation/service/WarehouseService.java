package com.chuanliang.operation.service;

import com.chuanliang.operation.entity.WarehouseRecord;
import com.chuanliang.operation.repository.WarehouseRecordRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

@Service
@Slf4j
@RequiredArgsConstructor
@Transactional
public class WarehouseService {

    private final WarehouseRecordRepository warehouseRecordRepository;

    public WarehouseRecord createWarehouseRecord(WarehouseRecord record) {
        log.info("Creating warehouse record for businessNo={}", record.getBusinessNo());
        return warehouseRecordRepository.save(record);
    }

    @Transactional(readOnly = true)
    public List<WarehouseRecord> getRecordsByBusinessNo(String businessNo) {
        return warehouseRecordRepository.findByBusinessNo(businessNo);
    }
}
