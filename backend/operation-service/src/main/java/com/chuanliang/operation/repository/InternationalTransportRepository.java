package com.chuanliang.operation.repository;

import com.chuanliang.operation.entity.InternationalTransport;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface InternationalTransportRepository extends JpaRepository<InternationalTransport, Long> {

    List<InternationalTransport> findByBusinessNo(String businessNo);

    Optional<InternationalTransport> findByTransportNo(String transportNo);
}
