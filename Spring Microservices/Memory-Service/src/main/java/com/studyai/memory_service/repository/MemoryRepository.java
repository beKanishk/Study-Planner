package com.studyai.memory_service.repository;

import com.studyai.memory_service.model.MemoryRecord;
import org.springframework.data.mongodb.repository.MongoRepository;
import java.util.List;

public interface MemoryRepository extends MongoRepository<MemoryRecord, String> {
    List<MemoryRecord> findByUserId(String userId);
}