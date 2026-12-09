import api from './api';

export interface ChatRequest {
  message: string;
  session_id: string;
  referrer?: string;
  viewed_ids?: number[];
}

export interface ChatResponse {
  reply: string;
  session_id: string;
  lead_captured: boolean;
}

export const chatService = {
  sendMessage: async (data: ChatRequest): Promise<ChatResponse> => {
    const response = await api.post<ChatResponse>('/chat', data);
    return response.data;
  },
  clearSession: async (sessionId: string) => {
    const response = await api.delete(`/chat/session/${sessionId}`);
    return response.data;
  }
};
