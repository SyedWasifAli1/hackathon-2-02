'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useParams } from 'next/navigation';
import { useTasks } from '@/lib/hooks/use-tasks';
import { useAuth } from '@/lib/hooks/auth-provider';
import { taskService } from '@/services/task-service';
import { TaskEditForm } from '@/components/tasks/task-edit-form';

export default function EditTaskPage() {
  const router = useRouter();
  const params = useParams();
  const taskId = params.id as string;
  const { user } = useAuth();
  const { updateTask, loading: tasksLoading } = useTasks();

  const [initialData, setInitialData] = useState({
    title: '',
    description: '',
    priority: 'medium' as 'low' | 'medium' | 'high',
  });
  const [completed, setCompleted] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);

  // Fetch task data based on ID
  useEffect(() => {
    const fetchTask = async () => {
      if (!user?.id) {
        setError('User not authenticated');
        setLoading(false);
        return;
      }

      try {
        // We'll use the task service directly to get the single task
        const task = await taskService.getTaskById(user.id, taskId);
        setInitialData({
          title: task.title,
          description: task.description || '',
          priority: task.priority || 'medium',
        });
        setCompleted(task.completed);
        setLoading(false);
      } catch (err) {
        setError('Failed to load task. Please try again.');
        setLoading(false);
        console.error('Error fetching task:', err);
      }
    };

    if (user?.id) {
      fetchTask();
    }
  }, [taskId, user?.id]);

  const handleSubmit = async (formData: { title: string; description?: string; priority: 'low' | 'medium' | 'high' }) => {
    if (!user?.id) {
      setError('User not authenticated');
      return;
    }

    setIsSubmitting(true);

    try {
      // Update the task using the useTasks hook which handles optimistic updates
      await updateTask(taskId, {
        title: formData.title,
        description: formData.description || null,
        completed,
        priority: formData.priority,
        due_date: null, // Add due_date if needed
      });

      // Redirect to task list after successful update
      router.push('/tasks/list');
      router.refresh();
    } catch (err) {
      setError('An error occurred while updating the task. Please try again.');
      console.error('Task update error:', err);
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleCancel = () => {
    router.push('/tasks/list');
  };

  if (loading) {
    return (
      <div className="max-w-2xl mx-auto px-4 py-8">
        <div className="flex justify-center items-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-cyan-600"></div>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-2xl mx-auto px-4 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900">Edit Task</h1>
        <p className="text-gray-600 mt-2">Update details for your task #{taskId}</p>
      </div>

      <div className="bg-white/80 backdrop-blur-sm p-6 rounded-xl border border-cyan-100 shadow-sm">
        {error && (
          <div className="bg-red-50 text-red-700 p-3 rounded-md mb-6">
            {error}
          </div>
        )}

        <div className="space-y-6">
          <div className="flex items-center">
            <input
              id="completed"
              name="completed"
              type="checkbox"
              checked={completed}
              onChange={(e) => setCompleted(e.target.checked)}
              className="h-4 w-4 text-cyan-600 focus:ring-cyan-500 border-gray-300 rounded"
              disabled={isSubmitting}
            />
            <label htmlFor="completed" className="ml-2 block text-sm text-gray-700">
              Mark as completed
            </label>
          </div>

          <TaskEditForm
            initialData={initialData}
            onSubmit={handleSubmit}
            onCancel={handleCancel}
            isLoading={isSubmitting}
          />
        </div>
      </div>
    </div>
  );
}