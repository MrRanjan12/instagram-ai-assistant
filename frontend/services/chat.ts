import axios from "axios";

const API = "http://127.0.0.1:8000";

// 👥 Get all users
export const getUsers = async () => {
  const res = await axios.get(`${API}/chat/users`);
  return res.data || [];
};

// 💬 Get chat messages
export const getChat = async (userId: string) => {
  const res = await axios.get(`${API}/chat/${userId}`);
  return res.data || [];
};

// 📤 Send message
export const sendMessage = async (userId: string, message: string) => {
  const res = await axios.post(`${API}/chat/send`, {
    user_id: userId,
    message,
    role: "user",
  });
  return res.data;
};