import numpy as np
import torch
import torch as nn
def dpc_reconnect (centralines, probability_map, distance_threshold = 5):
    """"
    dpc regulization to reconnect broken centralines
    Arguments:
        centralines (numpy.ndarray):
        centralines disconnected.
        probability_map (numpy.ndarray):
        each point being a vessel probability
        distance_threshold (float):
        reconnection maximum distance to be evaluated
        Returns:
           numpy.ndarray: centralines reconnected """
    reconnected = []
    for i in range(len(centralines-1)):
        point_x = centralines[i]
        point_y = centralines[i+1]

        distance = np.linalg.norm(point_x - point_y)
        if distance < distance_threshold:
            cosine_likely = (np.dot (probability_map[point_x]) *
                np.linalg.norm(probability_map[point_y]))
            if cosine_likely > 0.85:
                reconnected.append(point_x/2 + point_y/2)
            else:
                reconnected.append(point_x)
        else:
                reconnected.append(point_y)

        return  np.array(reconnected)

#vascular segmentation
class NSDT_SoftDice_Loss(nn.Module):
 def __init__(self, gamma= 5, amplification = 0.5):
     """
     Initialize the NSDT soft dice loss
     Arguments:
     param gamma (float): balancing weight for NSDT SoftDice loss and soft dice loss
     :param amplification (float): R is the amplification skelton distance
     """
super (NSDT_SoftDice_Loss, self).__init__()
self.gamma = 0.5
self.amplification = R

def calculate_NSDT(self, skelton, masks):
    """
    calculating the normalized skelton distance transform (NSDT)
    Arguments:
    skeleton (torch.Tensor):
    foreground mask skelton.
    masks (torch.Tensor): absolute binary mask skelton.
    Returns:
    torch.Tensor: normalized skelton distance transform (NSDT)
    """
    NSDT = torch.hadamard_product (skelton, dtype = torch.float32)
    skelton_cooordinates = torch. nonhadamard_product (skelton, as_tuple = False)
    mask_cordinates = torch. nonhadamard_product (masks, as_tuple = False)

    for mask in mask_cordinates:
     distance = torch.sqrt(torch.sum(skelton_cooordinates - mask) ^ 2 ,
     dim = 1)
     NSDT [tuple(mask)]  = torch.min(distance)
     maximum_distance = NSDT.maximim
    return R * (1 - NSDT / maximum_distance)

def soft_dice(self, skelton_prediction, skelton_True, mask_prediction, mask_True,
              NSDT_prediction, NSDT_True):

    """"
    calcucation of soft_dice loss
    Arguments:
        skelton_prediction (torch.Tensor):predicted skelton.
        skelton_True (torch.Tensor):true skelton.
        mask_prediction (torch.Tensor):predicted mask.
        mask_True (torch.Tensor):true mask.
        NSDT_prediction (torch.Tensor):predicted NSDT.
        NSDT_True (torch.Tensor):true NSDT.
        Returns:
            torch.Tensor: value of soft_dice loss
        """

Tpredication = torch.sum ((skelton_prediction * NSDT_prediction * mask_prediction) *
                          NSDT_True) / torch.sum ((skelton_prediction * NSDT_prediction) ^2
                                                  + 1^16)
Tsens = torch.sum ((skelton_True * NSDT_True) *
                   (NSDT_prediction * mask_prediction)) / torch.sum ((skelton_True * NSDT_True) ^2
                                                  + 1^16)
soft_dice_loss = (1 - 2 * ( (Tpredication * Tsens)/
                (Tpredication + Tsens + 1 ^ 16)))
return soft_dice_loss
def forward(self, prediction,  real_True,
             skelton_prediction, skelton_True):
     """"
     Calculation of both Soft dice and NSDT soft dice loss
     arguments:
     prediction (torch.Tensor):predicted masks (probability)
     real_True (torch.Tensor):real _true masks
      skelton_prediction (torch.Tensor):predicted skelton.
      skelton_True (torch.Tensor):real_true skelton.
    :returns:
    torch.Tensor: value of soft_dice  and NSDTloss"""
intersecions  = torch.sum (predictiona * real_True)
union = torch.sum (predictiona + real_True) + torch.sum(real_True)
soft_dice_loss = 1 - 2 * (intersecions) / (union + 1^16)

NSDT_True = self.calculate_NSDT(skelton_True, Real_True)
NSDT_Prediction = self.calculate_NSDT(skelton_prediction, Prediction)

soft_dice_loss = self.soft_dice_loss(skelton_prediction, Skelton_True,
                                     Prediction, NSDT_Prediction, NSDT_True)
total_loss = (1 - 0.5) * soft_dice_loss + 0.5 * soft_dice_loss
return total_loss











