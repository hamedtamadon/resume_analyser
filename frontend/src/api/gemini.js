import { apiGet } from "./client.js";

export function pingGemini() {
  return apiGet("/api/ping-gemini");
}
