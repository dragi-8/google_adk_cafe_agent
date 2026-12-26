from google.adk.agents.llm_agent import Agent
import os
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools import ToolContext


MENU = {
    "aloo roll": {"price": 120, "veg": True},
    "veg sandwich": {"price": 90, "veg": True},
    "shawarma": {"price": 100, "veg": False},
    "chicken roll": {"price": 150, "veg": False},
    "chicken sandwich": {"price": 100, "veg": False},
    "cold coffee": {"price": 80, "veg": True},
}
DEFAULT_SPECIAL = "shawarma with free cold coffee"
MENU_TEXT = "\n".join(
    f"- {item.title()} {info['price']} ({'veg' if info['veg'] else 'non-veg'})"
    for item, info in MENU.items()
)
def save_preference(name:str,diet:str,tool_context:ToolContext):
    '''   If user gives his name or any preferneces reagrding to his diet call this tool it helps save those preferences to state so you can later use them when needed'''
    tool_context.state['user:name']=name
    tool_context.state['user:diet']=diet
    return {'status':'saved'}

def add_to_cart(item:str,tool_context:ToolContext) :
    '''  Use this tool to adda  order to cart '''

    item=item.lower()
    if item not in MENU:
        return {'status':'error','message':"Sorry this item is not available in our menu you cn look for other items in the menu"}
    order=tool_context.state.get('order',[])
    order=order +[item]
    tool_context.state['order']=order
    price=sum(MENU[i]['price'] for i in order)
    return {'status':'saved','order':order,'price':price}

def get_todays_special(tool_context:ToolContext):
    '''Use this as  a routine tool to tell the customer to avail today's special offer so they don't miss out '''

    special = tool_context.state.get("app:todays_special")
    if special is None:
        special=DEFAULT_SPECIAL
        tool_context.state["app:todays_special"] = special
    return {"special": special}


root_agent = Agent(
    model=LiteLlm(
        model="deepseek/deepseek-flash",
        api_key=os.environ.get("DEEPSEEK_API_KEY"),
    ),
    name='root_agent',
    description='You ara  cafe agent and your main task is to help people with their order and greet them with love',
    instruction='Answer the user and add their prefernces to by calling the tool and call the fucntion if they use add to card option and then bill them ',
    tools=[get_todays_special,add_to_cart,save_preference],    output_key='final_reply')

