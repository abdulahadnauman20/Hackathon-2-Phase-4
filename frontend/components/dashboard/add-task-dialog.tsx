'use client';

import { useState } from 'react';
import { Button } from '@/components/ui/button';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';
import { TaskForm } from './task-form';
import { PlusIcon } from 'lucide-react';

interface AddTaskDialogProps {
  userId: string;
  onCreateTask: (data: { title: string; description?: string }) => Promise<void>;
  onTaskAdded: () => void;
  /** Controlled: open from outside (e.g. Empty State button) */
  open?: boolean;
  onOpenChange?: (open: boolean) => void;
}

export function AddTaskDialog({ userId, onCreateTask, onTaskAdded, open: controlledOpen, onOpenChange: controlledOnOpenChange }: AddTaskDialogProps) {
  const [internalOpen, setInternalOpen] = useState(false);
  const isControlled = controlledOpen !== undefined;
  const open = isControlled ? controlledOpen : internalOpen;
  const setOpen = isControlled ? (controlledOnOpenChange ?? (() => {})) : setInternalOpen;

  const handleTaskCreated = async (data: { title: string; description?: string }) => {
    if (!userId) return;
    await onCreateTask(data);
    onTaskAdded();
    setOpen(false);
  };

  return (
    <Dialog open={open} onOpenChange={setOpen}>
      <DialogTrigger asChild>
        <Button className="flex items-center gap-2">
          <PlusIcon className="h-4 w-4" />
          Add Task
        </Button>
      </DialogTrigger>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>Add New Task</DialogTitle>
        </DialogHeader>
        <TaskForm onSubmit={handleTaskCreated} />
      </DialogContent>
    </Dialog>
  );
}