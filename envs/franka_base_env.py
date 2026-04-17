from isaacgym import gymapi, gymutil, gymtorch
import numpy as np
import torch


class FrankaBaseEnv:
    """
        Franka 基础环境
        负责：
        - Isaac Gym 初始化
        - 场景创建
        - Franka 加载
        - 状态获取
    """
    def __init__(self):

        self.num_envs = 1

        self.device = 'cuda:0'

        self.gym = gymapi.acquire_gym()

        self._create_sim()
        self._create_envs()
        self._create_viewer()

        


        pass


    def _create_sim(self):
        sim_params = gymapi.SimParams()

        # 设置仿真向上的方向
        sim_params.up_axis = gymapi.UP_AXIS_Z

        # 设置重力方向
        sim_params.gravity = gymapi.Vec3(0.0, 0.0, -9.81)

        # 设置仿真步长
        sim_params.dt = 1.0 / 60.0

        # 设置子步长
        sim_params.substeps = 2


        sim_params.physx.num_position_iterations = 8
        sim_params.physx.num_velocity_iterations = 1
        sim_params.use_gpu_pipeline = True
        sim_params.physx.use_gpu = True


        self.sim = self.gym.create_sim(0, 0, gymapi.SIM_PHYSX, sim_params)

        plane_params = gymapi.PlaneParams()
        plane_params.normal = gymapi.Vec3(0.0, 0.0, 1.0)
        self.gym.add_ground(self.sim, plane_params)






    def _create_franka(self):
        pass



    def _create_envs(self):
        env_min = gymapi.Vec3(-2.0, -2.0, 0.0)
        env_max = gymapi.Vec3(2.0, 2.0, 3.0)
        self.env = self.gym.create_env(self.sim, env_min, env_max, 1)


    def _create_viewer(self):
        self.viewer = self.gym.create_viewer(self.sim, gymapi.CameraProperties())
        self.gym.viewer_camera_look_at(
            self.viewer, None,
            gymapi.Vec3(0.8, -0.8, 1.4),
            gymapi.Vec3(0.3, 0.0, 0.76),
        )






if __name__ == '__main__':
    env = FrankaBaseEnv()