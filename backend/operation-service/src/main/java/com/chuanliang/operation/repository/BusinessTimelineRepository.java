package com.chuanliang.operation.repository;

import com.chuanliang.operation.entity.BusinessTimeline;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface BusinessTimelineRepository extends JpaRepository<BusinessTimeline, Long> {

    List<BusinessTimeline> findByBusinessNoOrderByCreatedAtAsc(String businessNo);

    List<BusinessTimeline> findByNodeTypeAndNodeStatus(String nodeType, String nodeStatus);
}
