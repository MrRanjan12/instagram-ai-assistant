export interface ChatMessage {
  id: number;
  user_id: string;
  message: string;
  role: "user" | "assistant";
  created_at: string;
}