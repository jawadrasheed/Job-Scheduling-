from minimalcluster import MasterNode
import task_utils
import time

if __name__ == "__main__":
    destdir = "./tasks"
    task_utils.generate_directories(destdir, n_dirs=100, files_per=10)
    tasks = task_utils.read_tasks_from_dirs(destdir, max_dirs=10)

    timeline = task_utils.schedule_edf(tasks)
    print("Timeline segments (start, end, task_id):")
    for seg in timeline:
        print(seg)

    master = MasterNode()
    master.start_master_server()
    expr = 'f = lambda x: x[0] + x[1]'
    master.load_envir(expr, from_file=False)
    master.register_target_function("f")
    master.load_args([(1,2), (3,4), (5,6), (7,8)])
    res = master.execute()
    print("Results from cluster:", res)
    master.shutdown()
