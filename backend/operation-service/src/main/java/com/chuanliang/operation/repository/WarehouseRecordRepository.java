package com.chuanliang.operation.repository;

import com.chuanliang.operation.entity.WarehouseRecord;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface WarehouseRecordRepository extends JpaRepository<WarehouseRecord, Long> {

    List<WarehouseRecord> findByBusinessNo(String businessNo);
}
