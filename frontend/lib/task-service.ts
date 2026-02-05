import { apiClient } from './api-client';
import { authService } from './auth-service';

// Define the Task interface based on the backend contract
export interface Task {
  id: string;
  title: string;
  description?: string;
  completed: boolean;
  userId: string;
  createdAt: string;
  updatedAt: string;
}

// Define the response interface for task lists
export interface TaskListResponse {
  tasks: Task[];
  total: number;
}

// Define the request interface for creating/updating tasks
export interface TaskRequest {
  title: string;
  description?: string;
  completed?: boolean;
}

class TaskService {
  private static instance: TaskService;

  private constructor() {}

  public static getInstance(): TaskService {
    if (!TaskService.instance) {
      TaskService.instance = new TaskService();
    }
    return TaskService.instance;
  }

  /**
   * Get all tasks for the authenticated user
   */
  async getTasks(): Promise<Task[]> {
    try {
      // Get the user ID from the auth service
      const userId = authService.getUserId();

      if (!userId) {
        throw new Error('User not authenticated');
      }

      // Make the API call to get tasks for the user
      const response = await apiClient.get<Task[]>(`/api/${userId}/tasks`);
      return response;
    } catch (error) {
      console.error('Error fetching tasks:', error);
      throw error;
    }
  }

  /**
   * Get a specific task by ID
   */
  async getTaskById(taskId: string): Promise<Task> {
    try {
      const userId = authService.getUserId();

      if (!userId) {
        throw new Error('User not authenticated');
      }

      const response = await apiClient.get<Task>(`/api/${userId}/tasks/${taskId}`);
      return response;
    } catch (error) {
      console.error(`Error fetching task ${taskId}:`, error);
      throw error;
    }
  }

  /**
   * Create a new task
   */
  async createTask(taskData: TaskRequest): Promise<Task> {
    try {
      const userId = authService.getUserId();

      if (!userId) {
        throw new Error('User not authenticated');
      }

      const response = await apiClient.post<Task>(`/api/${userId}/tasks`, taskData);
      return response;
    } catch (error) {
      console.error('Error creating task:', error);
      throw error;
    }
  }

  /**
   * Update an existing task
   */
  async updateTask(taskId: string, taskData: TaskRequest): Promise<Task> {
    try {
      const userId = authService.getUserId();

      if (!userId) {
        throw new Error('User not authenticated');
      }

      const response = await apiClient.put<Task>(`/api/${userId}/tasks/${taskId}`, taskData);
      return response;
    } catch (error) {
      console.error(`Error updating task ${taskId}:`, error);
      throw error;
    }
  }

  /**
   * Toggle task completion status
   */
  async toggleTaskCompletion(taskId: string, currentCompletedStatus: boolean): Promise<Task> {
    try {
      const userId = authService.getUserId();

      if (!userId) {
        throw new Error('User not authenticated');
      }

      // Use PATCH to update only the completion status
      const response = await apiClient.patch<Task>(`/api/${userId}/tasks/${taskId}/complete`, {
        completed: !currentCompletedStatus // Toggle the status
      });
      return response;
    } catch (error) {
      console.error(`Error toggling task completion ${taskId}:`, error);
      throw error;
    }
  }

  /**
   * Update task completion status explicitly
   */
  async updateTaskCompletion(taskId: string, completed: boolean): Promise<Task> {
    try {
      const userId = authService.getUserId();

      if (!userId) {
        throw new Error('User not authenticated');
      }

      const response = await apiClient.patch<Task>(`/api/${userId}/tasks/${taskId}/complete`, {
        completed
      });
      return response;
    } catch (error) {
      console.error(`Error updating task completion ${taskId}:`, error);
      throw error;
    }
  }

  /**
   * Delete a task
   */
  async deleteTask(taskId: string): Promise<void> {
    try {
      const userId = authService.getUserId();

      if (!userId) {
        throw new Error('User not authenticated');
      }

      await apiClient.delete(`/api/${userId}/tasks/${taskId}`);
    } catch (error) {
      console.error(`Error deleting task ${taskId}:`, error);
      throw error;
    }
  }
}

export const taskService = TaskService.getInstance();