// Task service for handling task-related API operations
// This service provides methods for creating, reading, updating, and deleting tasks

import { apiClient } from './api-client';

export interface Task {
  id: string;
  title: string;
  description: string | null;
  completed: boolean;
  priority: 'low' | 'medium' | 'high';
  due_date?: string | null;
  user_id: string;
  created_at: string;
  updated_at: string;
}

export interface CreateTaskData {
  title: string;
  description?: string | null;
  completed?: boolean;
  priority?: 'low' | 'medium' | 'high';
  due_date?: string | null;
}

export interface UpdateTaskData {
  title?: string;
  description?: string | null;
  completed?: boolean;
  priority?: 'low' | 'medium' | 'high';
  due_date?: string | null;
}

class TaskService {
  /**
   * Get all tasks for the authenticated user
   */
  async getAllTasks(userId: string): Promise<Task[]> {
    return await apiClient.get<Task[]>(`/api/${userId}/tasks`);
  }

  /**
   * Get a specific task by ID
   */
  async getTaskById(userId: string, taskId: string): Promise<Task> {
    return await apiClient.get<Task>(`/api/${userId}/tasks/${taskId}`);
  }

  /**
   * Create a new task
   */
  async createTask(userId: string, data: CreateTaskData): Promise<Task> {
    return await apiClient.post<Task>(`/api/${userId}/tasks`, data);
  }

  /**
   * Update an existing task
   */
  async updateTask(userId: string, taskId: string, data: UpdateTaskData): Promise<Task> {
    return await apiClient.put<Task>(`/api/${userId}/tasks/${taskId}`, data);
  }

  /**
   * Toggle task completion status
   */
  async toggleTaskCompletion(userId: string, taskId: string, completed: boolean): Promise<Task> {
    return await apiClient.patch<Task>(`/api/${userId}/tasks/${taskId}/complete`, { completed });
  }

  /**
   * Delete a task
   */
  async deleteTask(userId: string, taskId: string): Promise<void> {
    await apiClient.delete<void>(`/api/${userId}/tasks/${taskId}`);
  }
}

export const taskService = new TaskService();