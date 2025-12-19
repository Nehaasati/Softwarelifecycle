from langgraph.graph import START, StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from IPython.display import display, Image
from Softwarelifecycle.workflow.State.state import SDLC
from Softwarelifecycle.workflow.Node.node import Initial_requirements,User_story,product_owner_review,design_document,design_review,generate_code,code_review,genrated_test_case,review_testcase,qa_testing,ser_story_routing,design_routing,code_routing,test_case_routing,qa_test_route
import time

builder = StateGraph(SDLC)

# Add nodes
builder.add_node("requirements", Initial_requirements)
builder.add_node("User_story", User_story)
builder.add_node("product_owner_review", product_owner_review)
builder.add_node("design_document", design_document)
builder.add_node("design_review", design_review)
builder.add_node("generate_code", generate_code)
builder.add_node("code_review", code_review)
builder.add_node("genrated_test_case", genrated_test_case)
builder.add_node("review_testcase", review_testcase)
builder.add_node("qa_testing",qa_testing)

# Add edges
builder.add_edge(START, "requirements")
builder.add_edge("requirements", "User_story")
builder.add_edge("User_story", "product_owner_review")

builder.add_conditional_edges(
    "product_owner_review",
    user_story_routing,
    {
        "design_document": "design_document",
        "User_story": "User_story"
    }
)

builder.add_edge("design_document", "design_review")

builder.add_conditional_edges(
    "design_review",
    design_routing,
    {
        "generate_code": "generate_code",
        "design_document": "design_document"
    }
)

builder.add_edge("generate_code", "code_review")


builder.add_conditional_edges(
    "code_review",
    code_routing,
    {
        "generate_code": "generate_code",
        "genrated_test_case": "genrated_test_case"  
    }
)

builder.add_edge("genrated_test_case", "review_testcase")


builder.add_conditional_edges(
    "review_testcase",
    test_case_routing,
    {
        "genrated_test_case": "genrated_test_case",
        "qa_testing":"qa_testing"
    }
)
builder.add_conditional_edges(
    "qa_testing",
    qa_test_route,
    {END: END, "generate_code": "generate_code"}
)

# Compile
memory = MemorySaver()
graph = builder.compile(
    interrupt_before=['product_owner_review', 'design_review', 'code_review', 'review_testcase'],
    checkpointer=memory
)

try:
    display(Image(graph.get_graph().draw_mermaid_png()))
except:
    print("Graph visualization not available")

