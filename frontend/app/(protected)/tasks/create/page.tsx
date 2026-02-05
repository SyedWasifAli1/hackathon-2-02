'use client';

import React, { useState } from 'react';
import { useRouter } from 'next/navigation';
import { toast } from 'sonner';
import { TaskCreateForm } from '@/components/tasks/task-create-form';
import { useAuth } from '@/lib/hooks/auth-provider';
import { useTasks } from '@/lib/hooks/use-tasks';

export default function CreateTaskPage() {
  const router = useRouter();
  const { user } = useAuth();
  const { createTask } = useTasks();
  const [isSubmitting, setIsSubmitting] = useState(false);

  const handleCreateTask = async (formData: { title: string; description?: string }) => {
    if (!user?.id) {
      toast.error('You must be logged in to create a task');
      return;
    }

    setIsSubmitting(true);

    try {
      // Prepare the task data
      const taskData = {
        title: formData.title,
        description: formData.description || null,
        completed: false,
      };

      // Create the task using the tasks hook which handles optimistic updates
      await createTask(taskData);

      toast.success('Task created successfully!');

      // Redirect back to the task list
      router.push(`/tasks/list`);
    } catch (error) {
      console.error('Error creating task:', error);
      toast.error('Failed to create task. Please try again.');
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleCancel = () => {
    router.push('/tasks/list');
  };

  if (!user) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <p>Please log in to create tasks.</p>
      </div>
    );
  }

  return (
    <div className="container mx-auto py-10 px-4 max-w-2xl">
      <div className="mb-8">
        <h1 className="text-3xl font-bold">Create New Task</h1>
        <p className="text-muted-foreground mt-2">
          Add a new task to your todo list
        </p>
      </div>

      <div className="bg-card rounded-lg border p-6 shadow-sm">
        <TaskCreateForm
          onSubmit={handleCreateTask}
          onCancel={handleCancel}
          isLoading={isSubmitting}
        />
      </div>
    </div>
  );
}