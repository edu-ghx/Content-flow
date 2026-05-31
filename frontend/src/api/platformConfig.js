import request from "./request";

export function getPlatformConfigs() {
  return request.get("/api/platform-configs");
}

export function getPlatformConfig(platform) {
  return request.get(`/api/platform-configs/${platform}`);
}

export function upsertPlatformConfig(data) {
  return request.post("/api/platform-configs", data);
}

export function deletePlatformConfig(platform) {
  return request.delete(`/api/platform-configs/${platform}`);
}