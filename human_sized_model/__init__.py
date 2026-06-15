import bpy
import os
from bpy_extras.object_utils import AddObjectHelper

class MESH_OT_add_human_sized_model(bpy.types.Operator, AddObjectHelper):
    """Add a Human Sized Model to the scene"""

    bl_idname = "mesh.add_human_sized_model"
    bl_label = "Human Sized Model"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        # Get the path relative to this script
        addon_dir = os.path.dirname(os.path.realpath(__file__))
        fbx_path = os.path.join(addon_dir, "human.fbx")

        if not os.path.exists(fbx_path):
            self.report({'ERROR'}, f"FBX file not found: {fbx_path}")
            return {'CANCELLED'}

        # Deselect all objects to track what's imported
        bpy.ops.object.select_all(action='DESELECT')

        try:
            # Blender 4.5+ / 5.0 introduces a faster C++ FBX importer
            # We prefer it if available, falling back to the classic one.
            if hasattr(bpy.ops.wm, "fbx_import"):
                bpy.ops.wm.fbx_import(filepath=fbx_path)
            else:
                bpy.ops.import_scene.fbx(filepath=fbx_path)
        except Exception as e:
            self.report({'ERROR'}, f"Failed to import FBX: {str(e)}")
            return {'CANCELLED'}

        # Get imported objects (those that are now selected)
        # We find root objects to move them together
        imported_roots = [obj for obj in context.selected_objects if obj.parent is None]

        if not imported_roots:
            self.report({'WARNING'}, "No objects were imported from FBX")
            return {'FINISHED'}

        # Apply the transformation from AddObjectHelper (defaults to 3D Cursor)
        for obj in imported_roots:
            obj.location = self.location
            obj.rotation_euler = self.rotation
            # Handle scale if desired, though often FBX scale is preferred
            # obj.scale = (1, 1, 1) # or use self.scale if we add it

        return {'FINISHED'}

def menu_func(self, context):
    self.layout.operator(MESH_OT_add_human_sized_model.bl_idname, icon='USER')

def register():
    bpy.utils.register_class(MESH_OT_add_human_sized_model)
    bpy.types.VIEW3D_MT_mesh_add.append(menu_func)

def unregister():
    bpy.utils.unregister_class(MESH_OT_add_human_sized_model)
    bpy.types.VIEW3D_MT_mesh_add.remove(menu_func)

if __name__ == "__main__":
    register()
