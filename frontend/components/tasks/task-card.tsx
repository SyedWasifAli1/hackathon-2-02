import { Task } from '@/services/task-service';
import Link from 'next/link';

interface TaskCardProps {
  task: Task;
  onToggleCompletion: (id: string) => void;
  onDelete: (id: string) => void;
}

export default function TaskCard({ task, onToggleCompletion, onDelete }: TaskCardProps) {
  const taskId = `task-${task.id}`;

  return (
    <li
      className="p-4 hover:bg-gray-50/50 transition-colors border rounded-lg"
      role="listitem"
      aria-labelledby={`${taskId}-title`}
    >
      <div className="flex items-start">
        <input
          type="checkbox"
          id={`${taskId}-checkbox`}
          checked={task.completed}
          onChange={() => onToggleCompletion(task.id)}
          className="mt-1 h-5 w-5 text-cyan-600 rounded focus:ring-cyan-500 focus:ring-2"
          aria-labelledby={`${taskId}-title`}
          aria-describedby={`${taskId}-status`}
        />
        <div className="ml-4 flex-1">
          <div className="flex items-center justify-between">
            <h3
              id={`${taskId}-title`}
              className={`text-lg font-medium ${task.completed ? 'text-gray-500 line-through' : 'text-gray-900'}`}
            >
              {task.title}
            </h3>
            <span
              id={`${taskId}-status`}
              className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                task.completed ? 'bg-green-100 text-green-800' : 'bg-yellow-100 text-yellow-800'
              }`}
              aria-label={task.completed ? 'Completed' : 'Pending'}
            >
              {task.completed ? 'Completed' : 'Pending'}
            </span>
          </div>
          <p
            id={`${taskId}-description`}
            className="mt-1 text-gray-600"
          >
            {task.description || 'No description'}
          </p>
          <div className="mt-3 flex space-x-4" role="group" aria-label="Task actions">
            <Link
              href={`/(protected)/tasks/edit/${task.id}`}
              className="text-sm text-cyan-600 hover:text-cyan-900 underline focus:outline-none focus:ring-2 focus:ring-cyan-500 focus:rounded"
              aria-label={`Edit task: ${task.title}`}
            >
              Edit
            </Link>
            <button
              onClick={() => onDelete(task.id)}
              className="text-sm text-red-600 hover:text-red-900 underline focus:outline-none focus:ring-2 focus:ring-red-500 focus:rounded"
              aria-label={`Delete task: ${task.title}`}
            >
              Delete
            </button>
          </div>
        </div>
      </div>
    </li>
  );
}