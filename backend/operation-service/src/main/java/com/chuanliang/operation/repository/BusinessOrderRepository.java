package com.chuanliang.operation.repository;

import com.chuanliang.operation.entity.BusinessOrder;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.JpaSpecificationExecutor;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.Optional;

@Repository
public interface BusinessOrderRepository extends JpaRepository<BusinessOrder, Long>, JpaSpecificationExecutor<BusinessOrder> {

    Optional<BusinessOrder> findByBusinessNo(String businessNo);

    Page<BusinessOrder> findByCustomerId(Long customerId, Pageable pageable);

    Page<BusinessOrder> findByStatus(String status, Pageable pageable);

    Page<BusinessOrder> findByOperatorId(Long operatorId, Pageable pageable);

    @Query("SELECT b FROM BusinessOrder b WHERE b.status IN :statuses ORDER BY b.createdAt DESC")
    Page<BusinessOrder> findByStatuses(@Param("statuses") List<String> statuses, Pageable pageable);

    @Query("SELECT COUNT(b) FROM BusinessOrder b WHERE b.status = :status")
    long countByStatus(@Param("status") String status);

    @Query("SELECT COUNT(b) FROM BusinessOrder b WHERE b.status = 'ABNORMAL'")
    long countAbnormal();
}
