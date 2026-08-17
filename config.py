from dataclasses import dataclass
@dataclass
class AppConfig:
    width:int=1280; height:int=720; grid_resolution_px:int=12; local_grid_radius_px:int=480; global_grid_radius_cells:int=260
    detection_confidence:float=0.30; detection_iou:float=0.50; fused_conf_threshold:float=0.48; fusion_alpha:float=0.35
    camera_smoothing:float=0.22; mpc_horizon:int=8; mpc_speed_px:float=360; mpc_max_accel_px:float=1800
    mpc_w_goal:float=1.0; mpc_w_path:float=.35; mpc_w_collision:float=9.0; mpc_w_smooth:float=.18; mpc_w_speed:float=.03
    prediction_horizon_steps:int=12; prediction_dt:float=.12; prediction_damping:float=.90; max_prediction_speed_px:float=650
    occupancy_hit:float=.75; occupancy_miss:float=-.35; occupancy_clamp:float=4.0; occupancy_threshold:float=.8; map_decay:float=.995
    global_replan_every:int=18; waypoint_tolerance_px:int=34; mpc_collision_radius_px:float=34; stuck_window_sec:float=1.3; stuck_distance_px:float=10
    camera_conf_min:float=.25; title:str='YOLO 2D Bot V6 - Predictive Visual Agent'; frame_delay_ms:int=25; debug_panel_width:int=470
