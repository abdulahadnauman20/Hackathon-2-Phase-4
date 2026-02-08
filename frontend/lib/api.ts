import { authClient } from "./auth-client";

// Base API configuration
const BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

// Sanitize URL to prevent injection attacks
function sanitizeEndpoint(endpoint: string): string {
  if (endpoint.startsWith('//') || endpoint.includes('../') || endpoint.includes('./')) {
    throw new Error('Invalid endpoint format');
  }
  return endpoint.startsWith('/') ? endpoint : `/${endpoint}`;
}

// Get JWT token from Better Auth (requires jwtClient plugin)
async function getToken(): Promise<string | null> {
  try {
    const { data } = await authClient.token();
    return data?.token ?? null;
  } catch {
    return null;
  }
}

// Map backend snake_case task to frontend camelCase
function mapTask(task: Record<string, unknown>): Record<string, unknown> {
  return {
    id: task.id,
    userId: task.user_id,
    title: task.title,
    description: task.description ?? '',
    completed: task.completed ?? false,
    createdAt: task.created_at ? new Date(task.created_at as string) : new Date(),
    updatedAt: task.updated_at ? new Date(task.updated_at as string) : new Date(),
  };
}

// Generic API request function with JWT token
async function apiRequest<T>(
  endpoint: string,
  options: RequestInit = {}
): Promise<T> {
  const token = await getToken();

  const sanitizedEndpoint = sanitizeEndpoint(endpoint);
  const url = `${BASE_URL}${sanitizedEndpoint}`;

  const config: RequestInit = {
    headers: {
      "Content-Type": "application/json",
      ...(token && { Authorization: `Bearer ${token.replace(/[\r\n]/g, '')}` }),
      ...options.headers,
    },
    ...options,
  };

  try {
    const response = await fetch(url, config);

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      const rawErrorMessage = errorData.detail || `HTTP error! status: ${response.status}`;
      const errorMessage = rawErrorMessage.substring(0, 500);

      switch (response.status) {
        case 401:
          throw new Error("Unauthorized: Please log in again");
        case 403:
          throw new Error("Forbidden: You don't have access to this resource");
        case 404:
          throw new Error("Resource not found");
        default:
          throw new Error(typeof errorMessage === 'string' ? errorMessage : JSON.stringify(errorMessage));
      }
    }

    return await response.json();
  } catch (error) {
    if (error instanceof TypeError && error.message.includes('fetch')) {
      throw new Error("Network error: Unable to connect to the server");
    }
    throw error;
  }
}

// API functions for task operations (require userId for backend paths)
export const api = {
  async getTasks(userId: string): Promise<Record<string, unknown>[]> {
    const tasks = await apiRequest<Record<string, unknown>[]>(`/api/${userId}/tasks`);
    return Array.isArray(tasks) ? tasks.map(mapTask) : [];
  },

  async getTaskById(userId: string, id: number): Promise<Record<string, unknown>> {
    const task = await apiRequest<Record<string, unknown>>(`/api/${userId}/tasks/${id}`);
    return mapTask(task);
  },

  async createTask(userId: string, taskData: { title: string; description?: string }): Promise<Record<string, unknown>> {
    const task = await apiRequest<Record<string, unknown>>(`/api/${userId}/tasks`, {
      method: "POST",
      body: JSON.stringify(taskData),
    });
    return mapTask(task);
  },

  async updateTask(userId: string, id: number, taskData: { 
    title?: string; 
    description?: string; 
    completed?: boolean 
  }): Promise<Record<string, unknown>> {
    const task = await apiRequest<Record<string, unknown>>(`/api/${userId}/tasks/${id}`, {
      method: "PUT",
      body: JSON.stringify(taskData),
    });
    return mapTask(task);
  },

  async deleteTask(userId: string, id: number): Promise<void> {
    await apiRequest(`/api/${userId}/tasks/${id}`, {
      method: "DELETE",
    });
  },

  async toggleTaskComplete(userId: string, id: number): Promise<Record<string, unknown>> {
    const task = await apiRequest<Record<string, unknown>>(`/api/${userId}/tasks/${id}/complete`, {
      method: "PATCH",
    });
    return mapTask(task);
  },
};
