"use client";

import { useEffect, useState } from "react";
import { Button } from "@/components/ui/button";
import TaskList from "@/components/dashboard/task-list";
import EmptyState from "@/components/dashboard/empty-state";
import { AddTaskDialog } from "@/components/dashboard/add-task-dialog";
import { EditTaskDialog } from "@/components/dashboard/edit-task-dialog";
import DeleteConfirm from "@/components/dashboard/delete-confirm";
import { api } from "@/lib/api";
import { useUserSession } from "@/hooks/use-session";
import { Task } from "@/types";
import { toast } from "sonner";

export default function DashboardPage() {
  const { user, isAuthenticated, isLoading: authLoading } = useUserSession();
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [editTaskId, setEditTaskId] = useState<number | null>(null);
  const [deleteTaskId, setDeleteTaskId] = useState<number | null>(null);
  const [addDialogOpen, setAddDialogOpen] = useState(false);

  const fetchTasks = async () => {
    if (!user?.id) return;
    try {
      setLoading(true);
      const data = await api.getTasks(user.id);
      setTasks((data as Task[]) || []);
    } catch (err) {
      toast.error(err instanceof Error ? err.message : "Failed to load tasks");
      setTasks([]);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (isAuthenticated && user?.id) {
      fetchTasks();
    } else if (!authLoading) {
      setLoading(false);
    }
  }, [isAuthenticated, user?.id, authLoading]);

  const handleToggleComplete = async (id: number) => {
    if (!user?.id) return;
    try {
      const updated = await api.toggleTaskComplete(user.id, id);
      setTasks((prev) =>
        prev.map((t) => (t.id === id ? (updated as Task) : t))
      );
    } catch (err) {
      toast.error(err instanceof Error ? err.message : "Failed to update task");
    }
  };

  const handleEdit = (id: number) => {
    setEditTaskId(id);
  };

  const handleEditTaskUpdated = async () => {
    setEditTaskId(null);
    await fetchTasks();
  };

  const handleDelete = (id: number) => {
    setDeleteTaskId(id);
  };

  const handleConfirmDelete = async () => {
    if (!user?.id || deleteTaskId === null) return;
    try {
      await api.deleteTask(user.id, deleteTaskId);
      setTasks((prev) => prev.filter((t) => t.id !== deleteTaskId));
      setDeleteTaskId(null);
    } catch (err) {
      toast.error(err instanceof Error ? err.message : "Failed to delete task");
    }
  };

  const handleTaskAdded = async () => {
    await fetchTasks();
  };

  const handleCreateTask = async (data: { title: string; description?: string }) => {
    if (!user?.id) return;
    try {
      await api.createTask(user.id, data);
      handleTaskAdded();
    } catch (err) {
      toast.error(err instanceof Error ? err.message : "Failed to create task");
      throw err;
    }
  };

  const editTask = editTaskId ? tasks.find((t) => t.id === editTaskId) : null;

  if (authLoading || (!isAuthenticated && loading)) {
    return (
      <div className="space-y-6">
        <div className="h-8 w-48 animate-pulse rounded bg-muted" />
        <div className="space-y-3">
          {[1, 2, 3].map((i) => (
            <div key={i} className="h-24 animate-pulse rounded-lg bg-muted" />
          ))}
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-6 max-w-4xl">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold">My Tasks</h1>
        <AddTaskDialog
          userId={user?.id ?? ""}
          onCreateTask={handleCreateTask}
          onTaskAdded={handleTaskAdded}
          open={addDialogOpen}
          onOpenChange={setAddDialogOpen}
        />
      </div>

      {tasks.length > 0 ? (
        <TaskList
          tasks={tasks}
          loading={loading}
          onToggleComplete={handleToggleComplete}
          onEdit={handleEdit}
          onDelete={handleDelete}
        />
      ) : (
        <EmptyState onAddClick={() => setAddDialogOpen(true)} />
      )}

      {editTask && (
        <EditTaskDialog
          task={editTask}
          onTaskUpdated={handleEditTaskUpdated}
          onUpdateTask={async (taskId, data) => {
            if (user?.id) await api.updateTask(user.id, taskId, data);
          }}
          open={editTaskId !== null}
          onOpenChange={(open) => !open && setEditTaskId(null)}
          showTrigger={false}
        />
      )}

      <DeleteConfirm
        isOpen={deleteTaskId !== null}
        onClose={() => setDeleteTaskId(null)}
        onConfirm={handleConfirmDelete}
        itemName={deleteTaskId ? tasks.find((t) => t.id === deleteTaskId)?.title ?? "this task" : ""}
      />
    </div>
  );
}
