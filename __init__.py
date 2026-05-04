import bpy
import bmesh
from mathutils import Vector

bl_info = {
    "name": "Absolute Move",
    "author": "sharo-jef",
    "version": (1, 0, 0),
    "blender": (4, 0, 0),
    "location": "View3D > Right-click Context Menu",
    "description": "Move selected objects or vertices to an absolute world-space coordinate",
    "category": "Object",
}


class OBJECT_OT_absolute_move(bpy.types.Operator):
    """Move to absolute world-space coordinates"""

    bl_idname = "view3d.absolute_move"
    bl_label = "Move to Absolute Location"
    bl_options = {"REGISTER", "UNDO"}

    loc: bpy.props.FloatVectorProperty(name="XYZ", subtype="TRANSLATION")  # type: ignore[assignment]

    @classmethod
    def poll(cls, context: bpy.types.Context) -> bool:
        return context.active_object is not None

    def invoke(self, context: bpy.types.Context, event: bpy.types.Event) -> set:
        obj = context.active_object

        if obj.mode == "EDIT":
            bm = bmesh.from_edit_mesh(obj.data)
            selected_verts = [v for v in bm.verts if v.select]
            if selected_verts:
                median_local = sum([v.co for v in selected_verts], Vector()) / len(
                    selected_verts
                )
                self.loc = obj.matrix_world @ median_local
            else:
                self.loc = obj.matrix_world.translation.copy()
        else:
            self.loc = obj.location.copy()

        return context.window_manager.invoke_props_dialog(self)

    def execute(self, context: bpy.types.Context) -> set:
        obj = context.active_object

        if obj.mode == "EDIT":
            bm = bmesh.from_edit_mesh(obj.data)
            selected_verts = [v for v in bm.verts if v.select]

            if not selected_verts:
                return {"CANCELLED"}

            median_local = sum([v.co for v in selected_verts], Vector()) / len(
                selected_verts
            )
            median_global = obj.matrix_world @ median_local
            offset_global = Vector(self.loc) - median_global

            mat_inv = obj.matrix_world.inverted()
            for v in selected_verts:
                v_global = obj.matrix_world @ v.co
                v_global += offset_global
                v.co = mat_inv @ v_global

            bmesh.update_edit_mesh(obj.data)
        else:
            for o in context.selected_objects:
                o.location = self.loc

        return {"FINISHED"}


def menu_func(self, context: bpy.types.Context) -> None:
    self.layout.separator()
    self.layout.operator_context = "INVOKE_DEFAULT"
    self.layout.operator(
        OBJECT_OT_absolute_move.bl_idname,
        text="Move to Absolute Location",
        icon="OBJECT_ORIGIN",
    )


def register() -> None:
    bpy.utils.register_class(OBJECT_OT_absolute_move)
    bpy.types.VIEW3D_MT_object_context_menu.append(menu_func)
    bpy.types.VIEW3D_MT_edit_mesh_context_menu.append(menu_func)


def unregister() -> None:
    bpy.utils.unregister_class(OBJECT_OT_absolute_move)
    bpy.types.VIEW3D_MT_object_context_menu.remove(menu_func)
    bpy.types.VIEW3D_MT_edit_mesh_context_menu.remove(menu_func)


if __name__ == "__main__":
    register()
