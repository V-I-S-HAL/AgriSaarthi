package com.agri.query.entity;

import com.fasterxml.jackson.annotation.JsonIgnore;
import jakarta.persistence.*;
import java.math.BigDecimal;
import java.time.LocalDateTime;

@Entity
@Table(name = "crop_image_analyses")
public class CropImageAnalysis {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Integer id;

    @JsonIgnore
    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "user_id")
    private User user;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "plot_id")
    private FarmPlot plot;

    @Column(name = "crop", length = 100)
    private String crop;

    @Column(name = "growth_stage", length = 100)
    private String growthStage;

    @Column(name = "language", length = 10, nullable = false)
    private String language;

    @Column(name = "image_storage_path", length = 500)
    private String imageStoragePath;

    @Column(name = "image_sha256", length = 64)
    private String imageSha256;

    @Column(name = "image_quality_status", length = 50)
    private String imageQualityStatus;

    @Column(name = "observed_symptoms", columnDefinition = "TEXT")
    private String observedSymptoms;

    @Column(name = "possible_causes", columnDefinition = "TEXT")
    private String possibleCauses;

    @org.hibernate.annotations.JdbcTypeCode(org.hibernate.type.SqlTypes.JSON)
    @Column(name = "classifier_candidates", columnDefinition = "jsonb")
    private String classifierCandidatesJson;

    @Column(name = "classifier_top1", length = 100)
    private String classifierTop1;

    @Column(name = "classifier_confidence", precision = 5, scale = 4)
    private BigDecimal classifierConfidence;

    @Column(name = "is_uncertain")
    private Boolean isUncertain;

    @Column(name = "additional_checks", columnDefinition = "TEXT")
    private String additionalChecks;

    @Column(name = "recommended_steps", columnDefinition = "TEXT")
    private String recommendedSteps;

    @Column(name = "advisory_summary", columnDefinition = "TEXT")
    private String advisorySummary;

    @org.hibernate.annotations.JdbcTypeCode(org.hibernate.type.SqlTypes.JSON)
    @Column(name = "retrieved_sources", columnDefinition = "jsonb")
    private String retrievedSourcesJson;

    @Column(name = "model_version", length = 100)
    private String modelVersion;

    @Column(name = "created_at")
    private LocalDateTime createdAt = LocalDateTime.now();

    public Integer getId() { return id; }
    public void setId(Integer id) { this.id = id; }

    public User getUser() { return user; }
    public void setUser(User user) { this.user = user; }

    public FarmPlot getPlot() { return plot; }
    public void setPlot(FarmPlot plot) { this.plot = plot; }

    public String getCrop() { return crop; }
    public void setCrop(String crop) { this.crop = crop; }

    public String getGrowthStage() { return growthStage; }
    public void setGrowthStage(String growthStage) { this.growthStage = growthStage; }

    public String getLanguage() { return language; }
    public void setLanguage(String language) { this.language = language; }

    public String getImageStoragePath() { return imageStoragePath; }
    public void setImageStoragePath(String imageStoragePath) { this.imageStoragePath = imageStoragePath; }

    public String getImageSha256() { return imageSha256; }
    public void setImageSha256(String imageSha256) { this.imageSha256 = imageSha256; }

    public String getImageQualityStatus() { return imageQualityStatus; }
    public void setImageQualityStatus(String imageQualityStatus) { this.imageQualityStatus = imageQualityStatus; }

    public String getObservedSymptoms() { return observedSymptoms; }
    public void setObservedSymptoms(String observedSymptoms) { this.observedSymptoms = observedSymptoms; }

    public String getPossibleCauses() { return possibleCauses; }
    public void setPossibleCauses(String possibleCauses) { this.possibleCauses = possibleCauses; }

    public String getClassifierCandidatesJson() { return classifierCandidatesJson; }
    public void setClassifierCandidatesJson(String classifierCandidatesJson) { this.classifierCandidatesJson = classifierCandidatesJson; }

    public String getClassifierTop1() { return classifierTop1; }
    public void setClassifierTop1(String classifierTop1) { this.classifierTop1 = classifierTop1; }

    public BigDecimal getClassifierConfidence() { return classifierConfidence; }
    public void setClassifierConfidence(BigDecimal classifierConfidence) { this.classifierConfidence = classifierConfidence; }

    public Boolean getIsUncertain() { return isUncertain; }
    public void setIsUncertain(Boolean isUncertain) { this.isUncertain = isUncertain; }

    public String getAdditionalChecks() { return additionalChecks; }
    public void setAdditionalChecks(String additionalChecks) { this.additionalChecks = additionalChecks; }

    public String getRecommendedSteps() { return recommendedSteps; }
    public void setRecommendedSteps(String recommendedSteps) { this.recommendedSteps = recommendedSteps; }

    public String getAdvisorySummary() { return advisorySummary; }
    public void setAdvisorySummary(String advisorySummary) { this.advisorySummary = advisorySummary; }

    public String getRetrievedSourcesJson() { return retrievedSourcesJson; }
    public void setRetrievedSourcesJson(String retrievedSourcesJson) { this.retrievedSourcesJson = retrievedSourcesJson; }

    public String getModelVersion() { return modelVersion; }
    public void setModelVersion(String modelVersion) { this.modelVersion = modelVersion; }

    public LocalDateTime getCreatedAt() { return createdAt; }
    public void setCreatedAt(LocalDateTime createdAt) { this.createdAt = createdAt; }
}
