package com.agri.query.dto;

import java.time.LocalDateTime;
import java.util.List;

public class CropAnalysisResponse {
    private Integer id;
    private String crop;
    private String growthStage;
    private String language;
    private String imageQualityStatus;
    private String observedSymptoms;
    private String possibleCauses;
    private List<CandidateConditionDto> candidateConditions;
    private Boolean isUncertain;
    private String additionalChecks;
    private String recommendedSteps;
    private String advisoryText;
    private List<Source> sources;
    private String modelVersion;
    private LocalDateTime createdAt;

    public Integer getId() { return id; }
    public void setId(Integer id) { this.id = id; }

    public String getCrop() { return crop; }
    public void setCrop(String crop) { this.crop = crop; }

    public String getGrowthStage() { return growthStage; }
    public void setGrowthStage(String growthStage) { this.growthStage = growthStage; }

    public String getLanguage() { return language; }
    public void setLanguage(String language) { this.language = language; }

    public String getImageQualityStatus() { return imageQualityStatus; }
    public void setImageQualityStatus(String imageQualityStatus) { this.imageQualityStatus = imageQualityStatus; }

    public String getObservedSymptoms() { return observedSymptoms; }
    public void setObservedSymptoms(String observedSymptoms) { this.observedSymptoms = observedSymptoms; }

    public String getPossibleCauses() { return possibleCauses; }
    public void setPossibleCauses(String possibleCauses) { this.possibleCauses = possibleCauses; }

    public List<CandidateConditionDto> getCandidateConditions() { return candidateConditions; }
    public void setCandidateConditions(List<CandidateConditionDto> candidateConditions) { this.candidateConditions = candidateConditions; }

    public Boolean getIsUncertain() { return isUncertain; }
    public void setIsUncertain(Boolean isUncertain) { this.isUncertain = isUncertain; }

    public String getAdditionalChecks() { return additionalChecks; }
    public void setAdditionalChecks(String additionalChecks) { this.additionalChecks = additionalChecks; }

    public String getRecommendedSteps() { return recommendedSteps; }
    public void setRecommendedSteps(String recommendedSteps) { this.recommendedSteps = recommendedSteps; }

    public String getAdvisoryText() { return advisoryText; }
    public void setAdvisoryText(String advisoryText) { this.advisoryText = advisoryText; }

    public List<Source> getSources() { return sources; }
    public void setSources(List<Source> sources) { this.sources = sources; }

    public String getModelVersion() { return modelVersion; }
    public void setModelVersion(String modelVersion) { this.modelVersion = modelVersion; }

    public LocalDateTime getCreatedAt() { return createdAt; }
    public void setCreatedAt(LocalDateTime createdAt) { this.createdAt = createdAt; }
}
