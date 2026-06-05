package com.chuanliang.operation.repository;

import com.chuanliang.operation.entity.Attachment;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface AttachmentRepository extends JpaRepository<Attachment, Long> {

    List<Attachment> findByBusinessNo(String businessNo);

    List<Attachment> findByBusinessNoAndCategory(String businessNo, String category);
}
