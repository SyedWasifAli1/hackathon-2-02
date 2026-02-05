// Dynamic route page for editing a specific task
// This will be replaced by the actual dynamic route at /[id]
// For now, we'll create a placeholder

export default function EditTaskPlaceholder() {
  return (
    <div className="max-w-2xl mx-auto px-4 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900">Edit Task</h1>
        <p className="text-gray-600 mt-2">Update details for your task</p>
      </div>

      <div className="bg-white/80 backdrop-blur-sm p-6 rounded-xl border border-cyan-100 shadow-sm">
        <div className="text-center py-8">
          <h2 className="text-xl font-semibold text-gray-800 mb-2">Dynamic Route Required</h2>
          <p className="text-gray-600">
            This page should be dynamically generated for individual tasks.
            The actual implementation will be at /tasks/edit/[id]/page.tsx
          </p>
        </div>
      </div>
    </div>
  );
}