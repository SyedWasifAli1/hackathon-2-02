'use client';

import { useEffect } from 'react';
import Link from 'next/link';
import { useTasks } from '@/lib/hooks/use-tasks';
import TaskList from '@/components/tasks/task-list';

export default function TaskListPage() {
  const {
    tasks,
    loading,
    error,
    toggleTaskCompletion,
    deleteTask
  } = useTasks();

  if (loading) {
    return (
      <div className="max-w-4xl mx-auto px-4 py-8">
        <div className="flex justify-center items-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-cyan-600"></div>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto px-4 py-8">
      <div className="mb-8">
        <div className="flex justify-between items-center">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">My Tasks</h1>
            <p className="text-gray-600 mt-2">Manage your todo list efficiently</p>
          </div>
          <Link
            href="/tasks/create"
            className="bg-cyan-600 text-white px-4 py-2 rounded-lg hover:bg-cyan-700 transition-colors"
          >
            Create Task
          </Link>
        </div>
      </div>

      {error && (
        <div className="bg-red-50 text-red-700 p-3 rounded-md mb-6">
          {error}
        </div>
      )}

      <div className="bg-white/80 backdrop-blur-sm rounded-xl border border-cyan-100 shadow-sm overflow-hidden">
        <TaskList
          tasks={tasks}
          onToggleCompletion={(id: string) => toggleTaskCompletion(id)}
          onDelete={(id: string) => deleteTask(id)}
        />
      </div>
    </div>
  );
}