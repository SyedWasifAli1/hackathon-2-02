import Link from 'next/link';

export default function DashboardPage() {
  return (
    <div className="max-w-4xl mx-auto px-4 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
        <p className="text-gray-600 mt-2">Welcome to your todo management dashboard</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <div className="bg-white/80 backdrop-blur-sm p-6 rounded-xl border border-cyan-100 shadow-sm">
          <h2 className="text-xl font-semibold text-gray-800">Total Tasks</h2>
          <p className="text-3xl font-bold text-cyan-600 mt-2">0</p>
          <p className="text-gray-600 text-sm mt-1">Tasks in your list</p>
        </div>

        <div className="bg-white/80 backdrop-blur-sm p-6 rounded-xl border border-cyan-100 shadow-sm">
          <h2 className="text-xl font-semibold text-gray-800">Completed</h2>
          <p className="text-3xl font-bold text-green-600 mt-2">0</p>
          <p className="text-gray-600 text-sm mt-1">Tasks finished</p>
        </div>

        <div className="bg-white/80 backdrop-blur-sm p-6 rounded-xl border border-cyan-100 shadow-sm">
          <h2 className="text-xl font-semibold text-gray-800">Pending</h2>
          <p className="text-3xl font-bold text-yellow-600 mt-2">0</p>
          <p className="text-gray-600 text-sm mt-1">Tasks to complete</p>
        </div>
      </div>

      <div className="bg-white/80 backdrop-blur-sm p-6 rounded-xl border border-cyan-100 shadow-sm mb-8">
        <h2 className="text-xl font-semibold text-gray-800 mb-4">Quick Actions</h2>
        <div className="flex flex-wrap gap-4">
          <Link
            href="/tasks/list"
            className="bg-cyan-600 text-white px-4 py-2 rounded-lg hover:bg-cyan-700 transition-colors"
          >
            View Tasks
          </Link>
          <Link
            href="/tasks/create"
            className="bg-gray-800 text-white px-4 py-2 rounded-lg hover:bg-gray-900 transition-colors"
          >
            Create Task
          </Link>
        </div>
      </div>

      <div className="bg-white/80 backdrop-blur-sm p-6 rounded-xl border border-cyan-100 shadow-sm">
        <h2 className="text-xl font-semibold text-gray-800 mb-4">Recent Activity</h2>
        <p className="text-gray-600">No recent activity yet. Start by creating your first task!</p>
      </div>
    </div>
  );
}