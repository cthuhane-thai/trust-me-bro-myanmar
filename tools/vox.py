"""Loads VoxCPM2 on the processor. Newer torch has no jit.script; it only speeds things up, so a plain function is used."""
import os,ctypes
k=ctypes.windll.kernel32; k.GetCurrentProcess.restype=ctypes.c_void_p; k.SetPriorityClass(ctypes.c_void_p(k.GetCurrentProcess()),0x4000)  # lower priority from the start
import torch
os.environ.setdefault("HF_HUB_OFFLINE","1")
if not hasattr(torch.jit,"script"): torch.jit.script=lambda f=None,*a,**k:f
torch.set_num_threads(7)
from voxcpm import VoxCPM
import inspect
def load():
    kw=dict(load_denoiser=False)
    p=inspect.signature(VoxCPM.from_pretrained).parameters
    if "optimize" in p: kw["optimize"]=False
    if "device" in p: kw["device"]="cpu"
    return VoxCPM.from_pretrained("E:/VoxCPM2/model",**kw)
