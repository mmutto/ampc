'''
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
% Copyright (C) 2023, Alexandre Didier, Jérôme Sieber, Rahel Rickenbach, Martina Roncoroni and Shao (Mike) Zhang, ETH Zurich,
% {adidier,mroncoroni,rrahel}@ethz.ch
%
% All rights reserved.
%
% This code is only made available for students taking the advanced MPC 
% class in the fall semester of 2024 (151-0371-00L) and is NOT to be 
% distributed.
%
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
'''

'''Parameters for each MPC controller and its associated simulation'''
from .params_mpc import MPCParams
from .params_nmpc import NonlinearMPCParams

from .params_rmpc import RMPCParams
from .params_rnmpc import NonlinearRMPCParams

from .params_rmpc_smpc import RMPCSMPCParams

from .params_unconstrained_mpc import UnconstrainedMPCParams

from .params_blr import BLRParams
