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

'''Controllers'''
from .mpc import MPC
from .nonlinear_mpc import NonlinearMPC

from .rmpc import RMPC
from .nonlinear_rmpc import NonlinearRMPC 

from .constraint_tightening_RMPC import ConstraintTighteningRMPC
from .constraint_tightening_SMPC import ConstraintTighteningSMPC

from .unconstrained_mpc import UnconstrainedMPC
