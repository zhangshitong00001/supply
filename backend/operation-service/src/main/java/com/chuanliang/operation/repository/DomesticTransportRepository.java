package com.chuanliang.operation.repository;

import com.chuanliang.operation.entity.DomesticTransport;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface DomesticTransportRepository extends JpaRepository<DomesticTransport, Long> {

    List<DomesticTransport> findByBusinessNo(String businessNo);
}
